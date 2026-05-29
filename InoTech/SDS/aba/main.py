import os
import json
import base64
import hashlib
import hmac
import datetime
import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from dotenv import load_dotenv

# 1. Load Environment Variables
load_dotenv()

app = FastAPI(title="ABA PayWay Success Build")

# 2. Config with Safety Checks
MERCHANT_ID = os.getenv("MERCHANT_ID", "ec463831")
# This fixes the "None" error by defaulting to an empty string if missing
HASH_KEY = os.getenv("HASH_KEY", "") 
PAYWAY_URL = "https://checkout-sandbox.payway.com.kh/api/payment-gateway/v1/payments/generate-qr"

# --- Models ---
class Item(BaseModel):
    name: str
    quantity: int
    price: float

class GenerateQRRequest(BaseModel):
    tran_id: str
    amount: float
    firstname: str
    lastname: str
    email: str
    phone: str
    items: List[Item]

# --- Hashing Logic ---
def create_aba_hash(fields: list) -> str:
    # Validate Key before processing
    if not HASH_KEY:
        raise ValueError("❌ STOP: HASH_KEY is missing in .env file!")

    raw_str = "".join(str(f) for f in fields)
    
    # Debug: Print the string being hashed (remove in production)
    print(f"DEBUG STR: {raw_str}")

    signature = hmac.new(
        HASH_KEY.encode("utf-8"),
        raw_str.encode("utf-8"),
        hashlib.sha512
    ).digest()
    return base64.b64encode(signature).decode("utf-8")

# --- Endpoint ---
@app.post("/generate-qr")
async def generate_qr(payload: GenerateQRRequest):
    # 1. Prepare Data
    req_time = datetime.datetime.now().strftime("%Y%m%d%H%M%S")
    amount_str = "{:.2f}".format(payload.amount)
    
    # 2. Encode Items (Minified JSON -> Base64)
    items_json = json.dumps([i.dict() for i in payload.items], separators=(',', ':'))
    items_b64 = base64.b64encode(items_json.encode("utf-8")).decode("utf-8")
    
    # 3. Hash Sequence (Strict Order for QR)
    # req_time + merchant_id + tran_id + amount + items + firstname + lastname + email + phone + type + payment_option
    hash_fields = [
        req_time, 
        MERCHANT_ID, 
        payload.tran_id, 
        amount_str, 
        items_b64, 
        payload.firstname, 
        payload.lastname, 
        payload.email, 
        payload.phone, 
        "purchase", 
        "abapay_khqr"
    ]
    
    generated_hash = create_aba_hash(hash_fields)

    # 4. Final Payload
    form_data = {
        "req_time": req_time,
        "merchant_id": MERCHANT_ID,
        "tran_id": payload.tran_id,
        "amount": amount_str,
        "firstname": payload.firstname,
        "lastname": payload.lastname,
        "email": payload.email,
        "phone": payload.phone,
        "type": "purchase",
        "payment_option": "abapay_khqr",
        "items": items_b64,
        "hash": generated_hash,
        "currency": "USD"
    }

    # 5. Send Request (Fixes 415 Error)
    async with httpx.AsyncClient() as client:
        # Use data= to send as 'application/x-www-form-urlencoded'
        response = await client.post(PAYWAY_URL, data=form_data)
        return response.json()