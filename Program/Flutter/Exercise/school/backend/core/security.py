from datetime import datetime, timedelta
from typing import Annotated,Dict, Optional
from urllib.parse import urlparse
from core.logger import logger

from fastapi import Depends, FastAPI, HTTPException, WebSocket, WebSocketException, status, Request
from fastapi.security import APIKeyHeader, OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel
from api.api_token.models import TBL_API_TOKEN
from api.system_setting.models import TBL_SYSTEM_SETTING
from config import settings
from api.user.models import TBL_USER, TBL_USER_LOCATION_ASSIGNMENT, TBL_USER_LOGIN_TOKEN, TBL_EXTERNAL_USER
from .db import db
from fastapi.encoders import jsonable_encoder
from lib.render_api import response_msg
import re
from datetime import datetime, timedelta
from pathlib import Path
# import jwt
from cryptography.hazmat.primitives import serialization
from cryptography.x509 import load_pem_x509_certificate
from cryptography.fernet import Fernet
import hashlib
import os

# to get a string like this run:
# openssl rand -hex 32
SECRET_KEY = settings.SECRET_KEY
ALGORITHM = settings.ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES = settings.ACCESS_TOKEN_EXPIRE_MINUTES

# In real project: load from env
# FERNET_KEY = os.environ.get("FERNET_KEY", Fernet.generate_key())
FERNET_KEY = os.environ.get("FERNET_KEY").encode()  # Fernet key must be 32 url-safe base64-encoded bytes
fernet = Fernet(FERNET_KEY)


class Token(BaseModel):
    access_token: str
    token_type: str


class TokenData(BaseModel):
    username: str | None = None


class User(BaseModel):
    id: str
    username: str
    email: str | None = None
    phone: str | None = None
    is_active: bool = False
    is_superuser: bool = False


class UserInDB(User):
    password: str


pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/token")


def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password):
    return pwd_context.hash(password)


def get_user(user_id: str):
    obj = db.query(TBL_USER).filter(TBL_USER.id==user_id).first()
    if obj:
        # return jsonable_encoder(obj)
        return obj


def authenticate_user(user_id: str, password: str):
    phone_pattern = re.compile(r'^\+?(\d[\d\-.\s]*)?(\(\d+\))?[\d\-.\s]*\d$')
    email_pattern = re.compile(r'^[\w\.-]+@[\w\.-]+\.\w+$')
    username_pattern = re.compile(r'^[a-zA-Z0-9_]{3,30}$')  # Adjust length as needed
    user = None
    
    if phone_pattern.match(user_id):
        user = db.query(TBL_USER).filter(TBL_USER.phone==user_id).first()
        
    elif email_pattern.match(user_id):
        user = db.query(TBL_USER).filter(TBL_USER.email==user_id).first()
        
    elif username_pattern.match(user_id):
        user = db.query(TBL_USER).filter(TBL_USER.username==user_id).first()
    
    # user = get_user(user_id)
    if not user:
        return False, None, False
    else:
        now = datetime.now()

        # --- Check if currently locked ---
        if getattr(user, "lock_until", None) and now < user.lock_until:
            return False, user, True
        
        user.attempt += 1
        db.add(user)
        db.commit()

        system_setting = db.query(TBL_SYSTEM_SETTING).first()
        if system_setting and system_setting.login_attempt > 0:
            if user.attempt >= system_setting.login_attempt:
                return False, user, True

    if not verify_password(password, user.password):
        print('=============', user.attempt)
        
        if user.attempt == 3: 
            user.lock_until = now + timedelta(minutes=1)

        elif user.attempt == 4: 
            user.lock_until = now + timedelta(minutes=15)
            
        db.add(user)
        db.commit()
        return False, user, getattr(user, "lock_until", None) and now < user.lock_until
    
    user.attempt = 0
    db.add(user)
    
    return True, user, False

def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_user_from_ws_token(websocket: WebSocket) -> dict:
    """
    Extracts and validates the user token from the WebSocket's Authorization header.

    Args:
    - websocket (WebSocket): The WebSocket connection.

    Returns:
    - dict: The user details if the token is valid.

    Raises:
    - WebSocketException: If the Authorization header is missing, invalid, or if the token cannot be validated.
    """

    # Extract token from Authorization header
    token = websocket.query_params.get('token')
    
    if not token:
        raise WebSocketException(
            code=status.WS_1008_POLICY_VIOLATION, 
            reason="Authorization header is required"
        )

    try:
        # Attempt to get the current user using the token
        user = await get_current_user(token, None)
        return user
    except Exception as e:
        # Log the exception for debugging purposes
        print(f"Error validating credentials: {e}")
        raise WebSocketException(
            code=status.WS_1008_POLICY_VIOLATION,
            reason="Could not validate credentials"
        )

async def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], request: Request):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        token_id: str = payload.get("tid")
        ult_obj = db.query(TBL_USER_LOGIN_TOKEN).\
            filter(TBL_USER_LOGIN_TOKEN.user_id == user_id).\
            filter(TBL_USER_LOGIN_TOKEN.token == token_id).\
            first()
        # print(ult_obj)
        if user_id is None or check_user_is_logout(payload):
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    user = get_user(user_id=user_id)
    if user is None:
        raise credentials_exception
    
    user.last_activity_at = datetime.now()
    db.add(user)
    db.commit()

    ula_obj = db.query(TBL_USER_LOCATION_ASSIGNMENT.accessible_branch_ids).\
        filter(TBL_USER_LOCATION_ASSIGNMENT.user_id == user.id).\
        filter(TBL_USER_LOCATION_ASSIGNMENT.accessible_company_id == ult_obj.working_company_id).\
        first()

    user.access_branches          = ula_obj.accessible_branch_ids if ula_obj else ''
    user.user_login_token_id      = token_id
    user.token_working_company_id = ult_obj.working_company_id
    user.token_working_branch_id  = ult_obj.working_branch_id

    return user

SDS_API_KEY_HEADER = APIKeyHeader(name="X-SDS-API-KEY", auto_error=False)

# This function validates the API key and returns the current user
async def get_current_user_api_key(
    request: Request,
    api_key: Optional[str] = Depends(SDS_API_KEY_HEADER),
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate API key",
        headers={"WWW-Authenticate": "Bearer"},
    )
    if not api_key:
        raise credentials_exception

    # Query the TBL_API_TOKEN to validate the API key and get the user_id
    user_id = None
    allowed_origins = None
    api_tokens = db.query(TBL_API_TOKEN).filter_by(revoked=False).all()
    for token in api_tokens:
        if verify_password(api_key, token.token_hash):
            
            # Update the last used timestamp
            token.last_used_at = datetime.now()
            db.commit()
            user_id = token.user_id
            allowed_origins = token.origins
            break
    
    if allowed_origins:
        allowed_origins = [origin.strip() for origin in token.origins.split(',')]
        if "*" not in allowed_origins:
            validate_origins(request, allowed_origins) 

    # Fetch the user information using the user_id
    user = get_user(user_id=user_id)
    if user is None:
        raise credentials_exception

    user.last_activity_at = datetime.now()
    db.add(user)
    db.commit()

    return user

def validate_origins(request, allowed_origins):
    """
    Validates the origin of incoming HTTP requests against a list of allowed origins.
    Args:
        request: The HTTP request object containing headers.
        allowed_origins (list): A list of allowed origin domains.
    Raises:
        HTTPException: With status code 403 if:
            - Origin header is missing
            - Origin header format is invalid
            - Origin domain is not in allowed_origins list
    Returns:
        None
    Example:
        >>> allowed = ['https://example.com', 'https://api.example.com']
        >>> validate_origins(request, allowed)
    """
    origin = request.headers.get("origin") or request.headers.get("referer")
            
    if not origin:
        raise HTTPException(status_code=403, detail="Origin header missing")
            
            # Extract domain from origin URL
    try:
        parsed_origin = urlparse(origin)
        origin_domain = f"{parsed_origin.scheme}://{parsed_origin.netloc}"
                
        logger.info(f"[api-token] Origin domain: {origin_domain}")
    except Exception:
        raise HTTPException(status_code=403, detail="Invalid origin format")
            
    if origin_domain not in allowed_origins:
        raise HTTPException(status_code=403, detail="Origin not allowed")

def check_user_is_logout(payload):
    uid: str = payload.get("sub")
    tid: str = payload.get("tid")
    obj = db.query(TBL_USER_LOGIN_TOKEN).\
    filter(TBL_USER_LOGIN_TOKEN.user_id == uid).\
    filter(TBL_USER_LOGIN_TOKEN.token == tid).\
    first()
    return False if obj else True

async def get_current_active_user(current_user: Annotated[User, Depends(get_current_user)], request: Request):
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    
    current_user.ip_address = request.headers.get("x-forwarded-for", request.client.host),
    current_user.user_agent = request.headers.get("user-agent")
    
    return current_user

async def get_current_user_api_token(current_user: Annotated[User, Depends(get_current_user_api_key)]):
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user

async def get_current_active_user_from_ws(
    current_user: Annotated[User, Depends(get_user_from_ws_token)]
):
    if not current_user.is_active:
        raise WebSocketException(
            code=status.WS_1003_UNSUPPORTED_DATA, reason="Inactive user"
        )
    
    return current_user


def check_valid_pin(pin):
    if len(pin) != 6:
        return False
        
    return True

def check_valid_password(passwd):
    # SpecialSym =['$', '@', '#', '%','!','^','&','*','(',')','-','+','_',',','.',':','{','}','[',']','\\','/','?','<','>']
    val = True
    if len(passwd) < 6:
        # print('length should be at least 6')
        val = False
    if len(passwd) > 20:
        # print('length should be not be greater than 20')
        val = False
 
    # Check if password contains at least one digit, uppercase letter, lowercase letter, and special symbol
    has_digit = False
    has_upper = False
    has_lower = False
    has_sym = False
    for char in passwd:
        if ord(char) >= 48 and ord(char) <= 57:
            has_digit = True
        elif ord(char) >= 65 and ord(char) <= 90:
            has_upper = True
        elif ord(char) >= 97 and ord(char) <= 122:
            has_lower = True
        else:
            has_sym = True
        # elif char in SpecialSym:
        #     has_sym = True
 
    if not has_digit:
        # print('Password should have at least one numeral')
        val = False
    if not has_upper:
        # print('Password should have at least one uppercase letter')
        val = False
    if not has_lower:
        # print('Password should have at least one lowercase letter')
        val = False
    if not has_sym:
        # print('Password should have at least one of the symbols $@#')
        val = False
 
    return val




def authenticate_ext_user(user_id: str, password: str):
    user = db.query(TBL_EXTERNAL_USER).filter(TBL_EXTERNAL_USER.phone==user_id).first()
    if not user:
        return False
    if not verify_password(password, user.password):
        return False
    return user

async def get_current_ext_user(token: Annotated[str, Depends(oauth2_scheme)],request: Request):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None or check_user_is_logout(payload):
            raise credentials_exception
            # return response_msg('Authenticate', "Could not validate credentials", 401, False)

    except JWTError:
        raise credentials_exception
        # return response_msg('Authenticate', "Could not validate credentials", 401, False)

    user = get_ext_user(user_id=user_id)
    if user is None:
        raise credentials_exception
        # return response_msg('Authenticate', "Could not validate credentials", 401, False)
    
    user.last_activity_at = datetime.now()
    db.add(user)
    db.commit()

    return user

async def get_current_active_ext_user(current_user: Annotated[User, Depends(get_current_ext_user)]):
    # print(current_user)
    if not current_user.is_active:
        return response_msg('Authenticate', "Inactive user", 401, False)
    return current_user

def get_ext_user(user_id: str):
    obj = db.query(TBL_EXTERNAL_USER).filter(TBL_EXTERNAL_USER.id==user_id).first()
    if obj:
        return obj
    

# generate private and public key
# openssl req -x509 -nodes -newkey rsa:2048 -keyout private_key.pem -out public_key.pem -subj "/CN=FastAPI"
def generate_jwt():
    now = datetime.utcnow()
    payload = {
        "iss": "https://auth.coffeemesh.io/",
        "sub": "ec7bbccf-ca89-4af3-82ac-b41e4831a962", "aud": "http://127.0.0.1:8000/orders",
        "iat": now.timestamp(),
        "exp": (now + timedelta(hours=24)).timestamp(), "scope": "openid",
    }
    private_key_text = (Path(__file__).parent / "../private_key.pem").read_text()
    private_key = serialization.load_pem_private_key(
        private_key_text.encode(),
        password=None,
    )
    return jwt.encode(payload=payload, key=private_key, algorithm="RS256")


def decode_and_validate_token(access_token): 
    """Validates an access token. If the token is valid, it returns the token payload. """
    public_key_text = (Path(__file__).parent / "../public_key.pem").read_text()
    public_key = load_pem_x509_certificate(public_key_text.encode()).public_key()
    return jwt.decode(
        access_token,
        key=public_key,
        algorithms=["RS256"],
        audience=["http:/ /127.0.0.1:8000/orders"],
    )


def encrypt_value(plain: str) -> str:
    return fernet.encrypt(plain.encode()).decode()

def decrypt_value(cipher: str) -> str:
    return fernet.decrypt(cipher.encode()).decode()

def hash_value(plain: str) -> str:
    return hashlib.sha256(plain.encode()).hexdigest()
