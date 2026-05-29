import time, uuid, os, random, json

from datetime import datetime, date
from typing import Annotated
from fastapi import Request, FastAPI, File, UploadFile
from fastapi.responses import JSONResponse
from PIL import Image
from resizeimage import resizeimage
from sqlalchemy import text, and_

from main import app, Body
from api.accounting.account.models import TBL_ACCOUNT
from api.currency.models import TBL_CURRENCY
from api.dashboard.models import TBL_DASHBOARD_ITEM, TBL_DASHBOARDS
from api.role.models import TBL_ROLE, TBL_ROLE_MODULE
from api.branch.models import TBL_BRANCH
from api.gender.models import TBL_GENDER
from .models import *
from core.crud_api import *
from core.db import db
from core.security import *
from .schemas import *
from config import root_path
import lib.datelib as datelib
from core.lib import getLang as ___, get_module_id
from ..company.models import TBL_COMPANY
from lib.render_api import response_msg, response_data
from api.position.models import *
from itertools import chain
from api.province.models import TBL_PROVINCE
import qrcode
from io import BytesIO
from lib.render_api import ResponseModel
from core.lib import check_is_superuser
from lib.join_helper import JoinHelper

class USER_CRUD_API(CRUDAPI):
    query_fields = ['first_name','last_name']

    def before_save(self, lang='en'):
        print('==== Body : ', self.item)

        id = self.item.get('id', None)
        if self.item['password']:
            self.item.update({'password': get_password_hash(self.item['password']) })
        else:
            self.item.pop('password')
        
        errors = {}
        obj = self.db.query(TBL_USER).filter(TBL_USER.username==self.item['username']).first()
        if obj and obj.id != id:
            errors.update({'username':'Username is already exist'})
            
        obj = self.db.query(TBL_USER).filter(TBL_USER.phone==self.item['phone']).first()
        if obj and obj.id != id:
            errors.update({'phone':'Phone number is already exist'})
        self.item.update({'phone': nomalize_phone(self.item['phone']) if self.item['phone'] else None})
            
        obj = self.db.query(TBL_USER).filter(TBL_USER.email==self.item['email']).first()
        if obj and obj.id != id:
            errors.update({'email':'Email is already exist'})

            
        if errors:
            raise ValueError(errors)
        
        user_id = self.item.get('id', None)

        try: 
            # leave_type_data = db.query(TBL_LEAVE_TYPE).filter(
            #     or_(
            #         and_(
            #             TBL_LEAVE_TYPE.company_id == self.current_user.token_working_company_id, 
            #             TBL_LEAVE_TYPE.branch_id == self.current_user.token_working_branch_id, 
            #             TBL_LEAVE_TYPE.active == True,
            #         ), 
            #         and_(
            #             TBL_LEAVE_TYPE.re_is_public == True, 
            #             TBL_LEAVE_TYPE.active == True, 
            #         )
            #     )
            # ).all()
            
            # if leave_type_data: 
            #     for leave in leave_type_data: 
            #         # Skip if leave balance already exists for this employee
            #         existing_balance = db.query(TBL_LEAVE_BALANCE).filter(
            #             TBL_LEAVE_BALANCE.user_id == self.current_user.id,
            #             TBL_LEAVE_BALANCE.year == datetime.now().year,
            #             TBL_LEAVE_BALANCE.leave_type_id == leave.id
            #         ).first()
            #         if existing_balance:
            #             continue

            #         entitled_day = round(((13 - datetime.now().month) / 12) * leave.max_day)
            #         leave_id = get_module_id(db, 'LeaveRequest', self.current_user.token_working_company_id)

            #         leave_balance = TBL_LEAVE_BALANCE(
            #             **{
            #                 'id'                : leave_id, 
            #                 'user_id'           : user_id,
            #                 'leave_type_id'     : leave.id,
            #                 'year'              : datetime.now().year,
            #                 'entitled_day'      : entitled_day,
            #                 'used_day'          : 0,
            #                 'remained_day'      : entitled_day,
            #                 "re_created_at"     : datetime.now(),
            #                 "re_created_by"     : self.current_user.id,
            #                 "re_updated_at"     : datetime.now(),
            #                 "re_updated_by"     : self.current_user.id,
            #                 "system_date"        : datetime.now(),
            #                 "authorization"     : [
            #                     {
            #                         "id": self.current_user.id,
            #                         "status": "APPROVED",
            #                         "datetime": str(datetime.now())
            #                     }
            #                 ],
            #                 "branch_id"         : self.current_user.token_working_branch_id,
            #                 "company_id"        : self.current_user.token_working_company_id,
            #             }
            #         )

            #         db.add(leave_balance)
            #         db.commit()

            valid, message = self.add_user_location_assignment()

            if not valid: 
                return False, message

            return True, ''
        except Exception as e: 
            db.rollback()
            return False, str(e)
        
    def before_update(self):
        id = self.item.get('id', None)
        if self.item['password']:
            self.item.update({'password': get_password_hash(self.item['password']) })
        else:
            self.item.pop('password')
            
        errors = {}
        obj = self.db.query(TBL_USER).filter(TBL_USER.id!=self.id).filter(TBL_USER.username==self.item['username']).first()
        if obj and obj.id != id:
            errors.update({'username':'Username is already exist'})
            
        obj = self.db.query(TBL_USER).filter(TBL_USER.id!=self.id).filter(TBL_USER.phone==self.item['phone']).first()
        if obj and obj.id != id:
            errors.update({'phone':'Phone number is already exist'})
            
        obj = self.db.query(TBL_USER).filter(TBL_USER.id!=self.id).filter(TBL_USER.email==self.item['email']).first()
        if obj and obj.id != id:
            errors.update({'email':'Email is already exist'})
        self.item.update({'phone': nomalize_phone(self.item['phone']) if self.item['phone'] else None})

        valid, message = self.add_user_location_assignment(is_update=True)
        if not valid: 
            return False, message
          
        if errors:
            raise ValueError(errors)
         
        return True, ''

    def get_header(self):
        return [
            {"field": "id", "text": "ID"},
            {"field": "first_name", "text": "First Name"},
            {"field": "last_name", "text": "Last Name"},
            {"field": "", "concat": [{"field": "first_name"}, {"field": "last_name"}], "label": "full_name", "text": "Full Name"},
            {"field": "email", "text": "Email"},
            {"field": "username", "text": "Username"},
            {'field': 'gender', "text":"Gender"},
            {"field": "description", "text": "Gender Name", "model": TBL_GENDER, "label": "gender_name"},
            {"field": "phone", "text": "Phone Number"},
            {"field": "date_of_birth", "text": "Date of Birth"},
            {"field": "is_active", "text": "Active"},
            {"field": "language", "text": "Language"},
            {"field": "notification", "text": "notification"},
            {"field": "name", "model": TBL_COMPANY, "label": "base_company_name", "text": "Base Company Name"},
            {"field": "name", "model": TBL_BRANCH, "label": "base_branch_name", "text": "Base Branch Name"},
            {"field": "employee_id", "text": "Employee ID"},
            {"field": "", "concat": [{"field": "first_name", "model": TBL_EMPLOYEE},{"field": "last_name", "model": TBL_EMPLOYEE}], "label": "employee_name", "text": "Employee Name"},
            {"field": "status", "text": "Status"},
            {"field": "name", "model": TBL_ROLE, "label": "role_name", "text": "Role Name"},
            {"field": "name_lc", "model": TBL_ROLE, "label": "role_name_lc", "text": "Role Name (Local)"},
        ]
        
    def get_list_query(self, model):
        query = JoinHelper(self.db, model)\
            .outerjoin(TBL_GENDER, TBL_GENDER.id == model.gender)\
            .outerjoin(TBL_EMPLOYEE, TBL_EMPLOYEE.id == model.employee_id)\
            .outerjoin(TBL_BRANCH, TBL_BRANCH.id == model.branch_id)\
            .outerjoin(TBL_COMPANY, TBL_COMPANY.id == model.company_id)\
            .outerjoin(TBL_USER_LOCATION_ASSIGNMENT, TBL_USER_LOCATION_ASSIGNMENT.user_id == model.id)\
            .outerjoin(TBL_ROLE, TBL_ROLE.id == TBL_USER_LOCATION_ASSIGNMENT.role_id)\
            .get_query()
        
        return query

    def set_default(self, is_default): 
        if is_default: 
            self.db.query(TBL_USER_LOCATION_ASSIGNMENT)\
                .filter(TBL_USER_LOCATION_ASSIGNMENT.user_id == self.item.get('user_id'))\
                .update({'is_default': False})

    def add_user_location_assignment(self, is_update=False): 
        now = datetime.now()
        roles = [i for i in self.item.get('roles', [])]

        if not roles: 
            return False, 'Role is required'

        try: 
            if roles: 
                data_row = []
                ids = []
                for role in roles: 
                    id = get_module_id(db, 'UserLocationAssignment', self.current_user.token_working_company_id)
                    ids.append(id)
                    role.update({'id': id, 'user_id': self.item.get('id')})

                    audit = {
                        "re_created_at"    : now,
                        "re_created_by"    : self.current_user.id,
                        "re_updated_at"    : now,
                        "re_updated_by"    : self.current_user.id,
                        "system_date"       : now,
                        "branch_id"        : self.current_user.token_working_branch_id,
                        "company_id"       : self.current_user.token_working_company_id,
                        "authorization": [
                            {
                                "id": self.current_user.id,
                                "status": "APPROVED",
                                "datetime": str(now)
                            }
                        ],
                    }

                    data_row.append({
                        **role,
                        **audit
                    })
                if is_update: 
                    db.query(TBL_USER_LOCATION_ASSIGNMENT).filter(
                        TBL_USER_LOCATION_ASSIGNMENT.user_id == self.item.get('id'),
                        TBL_USER_LOCATION_ASSIGNMENT.company_id == self.current_user.token_working_company_id,
                        # TBL_USER_LOCATION_ASSIGNMENT.branch_id == self.current_user.token_working_branch_id,
                    ).delete()
                    
                db.bulk_insert_mappings(TBL_USER_LOCATION_ASSIGNMENT, data_row)


                db.commit()
        except Exception as e: 
            db.rollback()
            return False, str(e)
        
        # Remove from schema to insert into user
        self.item.pop('roles', None)

        return True, ''

    

    def before_view_response(self, item):
        item_dict = item.get('item',{})

        # Get user work shift
        # ws_query = db.query(TBL_EMPLOYEE_WORKSHIFT.id, TBL_WORK_SHIFT.shift_type, TBL_WORK_SHIFT.start_time, TBL_WORK_SHIFT.end_time)\
        #     .outerjoin(TBL_WORK_SHIFT, TBL_WORK_SHIFT.id == TBL_EMPLOYEE_WORKSHIFT.work_shift_id)\
        #     .filter(
        #         TBL_EMPLOYEE_WORKSHIFT.employee_id == item_dict.get('employee_id'), 
        #         TBL_EMPLOYEE_WORKSHIFT.company_id == self.current_user.token_working_company_id,
        #         TBL_EMPLOYEE_WORKSHIFT.branch_id == self.current_user.token_working_branch_id,
        #     ).all()

        # workshifts = [{
        #     'name': i.shift_type,
        #     'start_time': i.start_time,
        #     'end_time': i.end_time,
        # } for i in ws_query]

        # item_dict.update({'workshifts': workshifts})

        # Get user role base current user company
        query = db.query(
            TBL_USER_LOCATION_ASSIGNMENT.id,
            TBL_USER_LOCATION_ASSIGNMENT.role_id, 
            TBL_ROLE.name, 
            TBL_USER_LOCATION_ASSIGNMENT.is_default, 
            TBL_USER_LOCATION_ASSIGNMENT.accessible_company_id, 
            TBL_USER_LOCATION_ASSIGNMENT.accessible_branch_ids, 
            TBL_USER_LOCATION_ASSIGNMENT.default_branch_id,
            TBL_COMPANY.name.label('accessible_company_name'),
            TBL_BRANCH.name.label('default_branch_name'),
        )\
            .outerjoin(TBL_ROLE, TBL_ROLE.id == TBL_USER_LOCATION_ASSIGNMENT.role_id)\
            .outerjoin(TBL_COMPANY, TBL_COMPANY.id == TBL_USER_LOCATION_ASSIGNMENT.accessible_company_id)\
            .outerjoin(TBL_BRANCH, TBL_BRANCH.id == TBL_USER_LOCATION_ASSIGNMENT.default_branch_id)\
            .filter(
                TBL_USER_LOCATION_ASSIGNMENT.user_id == item_dict.get('id'),
                TBL_USER_LOCATION_ASSIGNMENT.company_id == self.current_user.token_working_company_id,
                TBL_USER_LOCATION_ASSIGNMENT.branch_id == self.current_user.token_working_branch_id,
            ).all()
        
        def get_branch_data(company_id, branch_id):
            branch = self.db.query(TBL_BRANCH.id, TBL_BRANCH.name).filter(
                TBL_BRANCH.company_id == company_id,TBL_BRANCH.id == branch_id
            ).first()
            return { 'value': branch.id, 'title': branch.name } if branch else { 'value': '', 'title': ''}
        
        roles = [{
                'id'                     : i.id,
                'role_id'                : i.role_id,
                'role_name'              : i.name,
                'accessible_company_id'  : i.accessible_company_id,
                'accessible_company_name': i.accessible_company_name,
                'accessible_branch_ids'  : [get_branch_data(i.accessible_company_id,bid) for bid in (i.accessible_branch_ids).split(',')],
                'default_branch_id'      : i.default_branch_id,
                'default_branch_name'    : i.default_branch_name,
                'is_default'             : i.is_default,
            } for i 
            in query 
        ]
        item_dict.update({'roles': roles})
        return item

    def before_response(self, items, obj=None): 
        user_ids = [i.get('id') for i in items]

        query = db.query(TBL_USER_LOCATION_ASSIGNMENT).filter(
            TBL_USER_LOCATION_ASSIGNMENT.user_id.in_(user_ids)
        ).all()
        
        for item in items: 
            roles = [{
                    'role_id': i.role_id,
                    'accessible_company_id': i.accessible_company_id,
                    'accessible_branch_ids': [bid for bid in (i.accessible_branch_ids).split(',')],
                    'default_branch_id': i.default_branch_id,
                } for i 
                in query 
                if i.user_id == item.get('id')
            ]
            item.update({'roles': roles})
        
        return items
            
    def get_header_sub(self):
        return {
            'account_list': [
                {'field': 'id', "text":"ID"}, 
                {'field': 'currency_id', "text":"Currency"}, 
                {'field': 'description', 'model': TBL_CURRENCY, 'label': 'currency_name', "text":"Currency Name"},
                {'field': 'account_id', "text":"Account"}, 
                {'field': 'account_name', 'model': TBL_ACCOUNT, 'label': 'account_name', "text":"Account Name"}
            ]
        }
        
    def get_vsi_query(self, record_type=''):  
        model_account = getattr(self.moduleList, str(self.sub_models['account_list'].__name__) + record_type)
        return { 
            'account_list': self.db.query(model_account).\
                outerjoin(TBL_ACCOUNT, TBL_ACCOUNT.id == model_account.account_id).\
                outerjoin(TBL_CURRENCY, TBL_CURRENCY.id == model_account.currency_id) ,
        }
    
    

crud = USER_CRUD_API('User', 'users', TBL_USER, { 'account_list':TBL_USER_CASH_ACCOUNT }, 
    schema=UserSchema, 
    sub_schema=UserRoleListSchema
)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['User'])


class USER_LOCATION_ASSIGNMENT_CRUD_API(CRUDAPI):

    def get_header(self):
        return  [
            {'field': 'id', "text":"ID"}, 
            {'field': 'accessible_company_id', "text":"Accessible Company"}, 
            {'field': 'name', 'model': TBL_COMPANY, 'label': 'name', "text":"Company Name"},
            {'field': 'accessible_branch_ids', "text":"Accessible Branches"}, 
            {'field': 'default_branch_id', "text":"Default Branch"}, 
            {'field': 'name', 'model': TBL_BRANCH, 'label': 'default_branch_name', "text":"Default Branch Name"},
            {'field': 'role_id', 'text': 'Rold ID'},
            {'field': 'name', 'model': TBL_ROLE, 'label': 'role_name', "text":"Role Name"},
            {'field': 'is_default', 'text': 'Is Default'},
            {'field': 'user_id', 'text': 'User ID'},
        ]
    
    def get_list_query(self, model):
        return db.query(model).\
            outerjoin(TBL_COMPANY, TBL_COMPANY.id == model.accessible_company_id).\
            outerjoin(TBL_BRANCH, and_(TBL_BRANCH.id == model.default_branch_id,TBL_BRANCH.company_id == model.accessible_company_id)).\
            outerjoin(TBL_ROLE, TBL_ROLE.id == model.role_id)

    def before_view_response(self, item):
        item_dict = item.get('item',{})
        branch_ids = item_dict.get('accessible_branch_ids','').split(',')
        branches = self.db.query(
            TBL_BRANCH.name.label('title')
        ).\
        filter(TBL_BRANCH.id.in_(branch_ids)).all()
        branches = ','.join([branch.title for branch in branches])
        item_dict.update({'accessible_branches': branches})
        return item

    def set_default(self, is_default): 
        if is_default: 
            self.db.query(TBL_USER_LOCATION_ASSIGNMENT)\
                .filter(TBL_USER_LOCATION_ASSIGNMENT.user_id == self.item.get('user_id'))\
                .update({'is_default': False})

    def before_save(self): 
        user_id = self.item.get('user_id')
        company_id = self.item.get('accessible_company_id')

        query = db.query(TBL_USER_LOCATION_ASSIGNMENT).\
            filter(TBL_USER_LOCATION_ASSIGNMENT.user_id == user_id).\
            filter(TBL_USER_LOCATION_ASSIGNMENT.accessible_company_id == company_id).first()

        if query: 
            return False, 'User already has a location assignment for this company'

        self.set_default(self.item.get('is_default', False))

        return True, ''

    def before_update(self): 
        self.set_default(self.item.get('is_default', False))

        return True, ''
    
crud = USER_LOCATION_ASSIGNMENT_CRUD_API('UserLocationAssignment', 'user-location-assignment', TBL_USER_LOCATION_ASSIGNMENT, {}, schema=UserLocatinAssignmentSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['User'])


@app.post("/token", response_model=Token)
async def login_for_access_token(
    request  : Request,
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    lang     : str = 'en',
    db       : Session = Depends(get_db),
):
    # try:
        login_status, user, is_locked = authenticate_user(form_data.username, form_data.password)
        if not login_status:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Incorrect username or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        ula_obj = db.query(TBL_USER_LOCATION_ASSIGNMENT).\
            filter(TBL_USER_LOCATION_ASSIGNMENT.user_id==user.id).\
            filter(TBL_USER_LOCATION_ASSIGNMENT.is_default==True).\
            first()
        
        if not ula_obj:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="User has no location assignment. Please contact the administrator.",
                headers={"WWW-Authenticate": "Bearer"},
            )

        tid = str(uuid.uuid4())
        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": user.id, "tid":tid}, expires_delta=access_token_expires
        )

        dnow = datetime.now()  
        # db.query(TBL_USER_LOGIN_TOKEN).filter(TBL_USER_LOGIN_TOKEN.expire_at<=str(dnow)).delete()
        # obj = TBL_USER_LOGIN_TOKEN(**{
        #     'user_id': user.id,
        #     'token': tid,
        #     'device': request.headers.get('user-agent',''),
        #     're_created_at': dnow,
        #     'expire_at': str(dnow + access_token_expires), 
        #     'company_id': user.working_company_id, 
        # })
        # db.add(obj)
        # db.commit()


        client_source = request.headers.get('X-Client-Source', '')
        device = db.query(TBL_USER_LOGIN_TOKEN).filter(TBL_USER_LOGIN_TOKEN.user_id == user.id, TBL_USER_LOGIN_TOKEN.device.ilike('%mozilla%') if client_source != 'mobile' else ~TBL_USER_LOGIN_TOKEN.device.ilike('%mozilla%')).first()
        

        if device: 
            device.expire_at = str(dnow + access_token_expires)
            device.token = tid
            # device.company_id = ula_obj.accessible_company_id 
            db.commit()

        else: 
            obj = TBL_USER_LOGIN_TOKEN(**{
                'user_id'           : user.id,
                'token'             : tid,
                'device'            : request.headers.get('user-agent',''),
                're_created_at'     : dnow,
                'expire_at'         : str(dnow + access_token_expires),
                'company_id'        : ula_obj.accessible_company_id,
                'working_company_id': ula_obj.accessible_company_id if ula_obj else '',
                'working_branch_id' : ula_obj.default_branch_id if ula_obj else '',
                're_is_public'    : False  ,
            })

            db.add(obj)
            db.commit()

        return {"access_token": access_token, "token_type": "bearer"}
    # except Exception as e:
    #     db.rollback()
    #     logger.error(e)
    #     raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=core_lib.getLang(f'download_template_failed {e}', lang=lang))
    
@app.post("/api/v1/users/login", response_model=Token)
async def user_login_for_access_token(
    request  : Request,
    form_data: LoginPasswordSchema,
    db       : Session = Depends(get_db)
):
    # print(request.headers['user-agent'])
    # print(request.client)
    login_status, user, is_locked = authenticate_user(form_data.username, form_data.password)
    if not login_status:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    if is_locked:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="You have reached the maximum login attempt. Please try again later.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    if not user.is_active:
        print(f"User '{user.username}' is inactive — blocking login.")
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Your account is inactive. Please contact the administrator.",
        )

    tid = str(uuid.uuid4())
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.id, "tid":tid}, expires_delta=access_token_expires
    )
    
    ula_obj = db.query(TBL_USER_LOCATION_ASSIGNMENT).\
        filter(TBL_USER_LOCATION_ASSIGNMENT.user_id==user.id).\
        filter(TBL_USER_LOCATION_ASSIGNMENT.is_default==True).\
        first()
    
    if not ula_obj:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User has no location assignment. Please contact the administrator.",
            headers={"WWW-Authenticate": "Bearer"},
        )
    # 
    dnow = datetime.now()  
    db.query(TBL_USER_LOGIN_TOKEN).filter(TBL_USER_LOGIN_TOKEN.expire_at<=str(dnow)).delete()

    client_source = request.headers.get('X-Client-Source', '')

    device = db.query(TBL_USER_LOGIN_TOKEN).filter(TBL_USER_LOGIN_TOKEN.user_id == user.id, TBL_USER_LOGIN_TOKEN.device.ilike('%mozilla%') if client_source != 'mobile' else ~TBL_USER_LOGIN_TOKEN.device.ilike('%mozilla%')).first()
    
    if device: 
        device.expire_at            = str(dnow + access_token_expires)
        device.token                = tid
        # device.company_id           = user.base_company_id

        db.add(device)

    else: 
        obj = TBL_USER_LOGIN_TOKEN(**{
            'user_id'           : user.id,
            'token'             : tid,
            'device'            : request.headers.get('user-agent',''),
            're_created_at'     : dnow,
            'expire_at'         : str(dnow + access_token_expires),
            'company_id'        : ula_obj.accessible_company_id if ula_obj else '',
            'working_company_id': ula_obj.accessible_company_id if ula_obj else '',
            'working_branch_id' : ula_obj.default_branch_id if ula_obj else '',
        })
        db.add(obj)
    
    db.commit()

    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/api/v1/users/logout")
async def users_logout(
    request     : Request,
    current_user: Annotated[User, Depends(get_current_active_user)],
    token       : Annotated[str, Depends(oauth2_scheme)],
    db          : Session = Depends(get_db)
):
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    tid: str = payload.get("tid")
    db.query(TBL_USER_LOGIN_TOKEN).filter(TBL_USER_LOGIN_TOKEN.expire_at<=str(datetime.now())).delete()
    db.query(TBL_USER_LOGIN_TOKEN).\
    filter(TBL_USER_LOGIN_TOKEN.user_id == current_user.id).\
    filter(TBL_USER_LOGIN_TOKEN.token == tid).\
    delete()

    db.query(TBL_RECORD_LOCK).filter(
      TBL_RECORD_LOCK.locked_by   == current_user.id,
      TBL_RECORD_LOCK.company_id  == current_user.token_working_company_id
    ).delete()

    db.commit()
    
    return {
        "status" : "success",
        "message": "Logout successfully",
        "data"   : jsonable_encoder(current_user)
    }

@app.post('/api/v1/users/cancel-record-lock')
def cancel_record_lock(
    current_user: Annotated[User, Depends(get_current_active_user)], 
    module_id   : str = Body(...), 
    db          : Session = Depends(get_db),
): 
    db.query(TBL_RECORD_LOCK).\
        filter(TBL_RECORD_LOCK.locked_by == current_user.id).\
        filter(TBL_RECORD_LOCK.module_id == module_id).\
        filter(TBL_RECORD_LOCK.company_id == current_user.token_working_company).\
        delete()
    db.commit()

    return {
        "status" : "success",
        "message": "Record lock canceled successfully",
        "data"   : jsonable_encoder(current_user)
    }

# @app.get("/v1/users/me/", response_model=User)
@app.get("/api/v1/users/me")
async def read_users_me(
    current_user: Annotated[User, Depends(get_current_active_user)],
    lang        : str = "kh",
    db          : Session = Depends(get_db)
):
    # access_branches = current_user.access_branches.split(',')
    ab_query = db.query(TBL_USER_LOCATION_ASSIGNMENT).filter(TBL_USER_LOCATION_ASSIGNMENT.user_id==current_user.id, TBL_USER_LOCATION_ASSIGNMENT.accessible_company_id==current_user.token_working_company_id).all()
    access_branches = list(chain.from_iterable(
          x.accessible_branch_ids.split(',') for x in ab_query
      ))
    branches        = db.query(TBL_BRANCH.id, TBL_BRANCH.name).filter(TBL_BRANCH.id.in_(access_branches)).all()
    # company         = db.query(TBL_COMPANY.id).first()
    # w_obj           = db.query(TBL_WAREHOUSE).filter(TBL_WAREHOUSE.branch_id==current_user.working_branch).first()
    # warehouse_id    = w_obj.id if w_obj else ""

    roleObj = db.query(TBL_USER_LOCATION_ASSIGNMENT.id, TBL_ROLE.name,TBL_ROLE.is_superuser).\
        join(TBL_ROLE, TBL_USER_LOCATION_ASSIGNMENT.role_id==TBL_ROLE.id).\
        filter(TBL_USER_LOCATION_ASSIGNMENT.user_id==current_user.id).all()
        
    # store_salesman = db.query(TBL_STORE_SALESMAN). \
    #     filter(TBL_STORE_SALESMAN.user_id==current_user.id). \
    #     first()
        
    user_log_token = db.query(TBL_USER_LOGIN_TOKEN). \
        filter(TBL_USER_LOGIN_TOKEN.user_id == current_user.id). \
        order_by(TBL_USER_LOGIN_TOKEN.re_created_at.desc()). \
        first()
        
    employee_id = getattr(current_user, 'employee_id', None)

    employee = None
    department = None
    division = None
    user_position = None
    # if employee_id: 
    #     employee = db.query(TBL_EMPLOYEE).filter(TBL_EMPLOYEE.id == employee_id).first()

    # if employee: 
    #     user_position = db.query(TBL_POSITION).filter(TBL_POSITION.id==getattr(employee, 'position_id', None)).first()
    #     department = db.query(TBL_DEPARTMENT).filter(TBL_DEPARTMENT.id == getattr(employee, 'department_id', None)).first()
    #     division = db.query(TBL_DIVISION).filter(TBL_DIVISION.id == getattr(employee, 'division_id', None)).first()

    company_name = db.query(TBL_COMPANY.name).filter(TBL_COMPANY.id==current_user.token_working_company_id).first()
    branch_name = db.query(TBL_BRANCH.name).filter(TBL_BRANCH.id==current_user.token_working_branch_id).first()
        
    role = ''
    is_superuser = False
    for r in roleObj:
        role = r.name
        if r.is_superuser:
            is_superuser = True
            break
        
    data = {
        'id'             : current_user.id,
        'username'       : current_user.username,
        'email'          : current_user.email,
        'phone'          : current_user.phone,
        'first_name'     : current_user.first_name,
        'last_name'      : current_user.last_name,
        'date_of_birth'  : current_user.date_of_birth,
        'full_name'      : current_user.full_name,
        'photo'          : current_user.photo,
        'photo_link'     : f"{os.getenv('APP_URL','')}/static/images/User/{current_user.photo}" if current_user.photo else None,
        'gender'         : current_user.gender,
        'language'       : current_user.language,
        'is_superuser'   : is_superuser,
        'role'           : role,
        'roles'          : jsonable_encoder(roleObj),
        'access_branches': jsonable_encoder(branches),
        'working_branch_id' : current_user.token_working_branch_id,
        'working_company_id': current_user.token_working_company_id,
        'working_branch_name': branch_name.name if branch_name else '',
        'working_company_name': company_name.name if company_name else '',
        'position_id'    : getattr(employee, 'position_id', '') if employee else "",
        'position'       : getattr(user_position, 'description', '') if user_position else '',
        # 'store_id'       : store_salesman.parent_id if store_salesman else "",
        'log_time'       : user_log_token.re_created_at.strftime('%Y-%m-%d %H:%M:%S') if user_log_token else "",
        'company_id'     : current_user.company_id,
        'employee_id'    : employee_id, 
        'employee_name'  : f'{employee.first_name} {employee.last_name}' if employee else "",
        'employee_name_lc': f'{employee.first_name_lc} {employee.last_name_lc}' if employee else "",
        'department_id'  : getattr(department, 'id', '') if department else "",
        'department_name'     : getattr(department, 'name', '') if department else "",
        'department_name_lc'  : getattr(department, 'name_lc', '') if department else "",
        'division_id'  : getattr(division, 'id', '') if division else "",
        'division_name'     : getattr(division, 'name', '') if division else "",
        'division_name_lc'  : getattr(division, 'name_lc', '') if division else "",
    }
    return JSONResponse({
        'ok'        : True,
        'status'    : 200,
        'title'     : 'User',
        "message"   : 'User data retrieved successfully',
        "error"     : {},
        'data'      : jsonable_encoder(data),
        "request_id": app.state.request_id
    }, status_code = 200)

@app.get('/get-user-permissions')
def get_user_permissions(
    current_user    : Annotated[User, Depends(get_current_active_user)],
    db              : Session = Depends(get_db)
): 
    data = []
    if core_lib.check_is_superuser(db, current_user): 
        m_query = db.query(TBL_MODULE.id, TBL_MODULE.name, TBL_ROLE_MODULE.permission).\
            outerjoin(TBL_ROLE_MODULE, TBL_ROLE_MODULE.module_id == TBL_MODULE.id).\
            all()

        data = [
            {
                'id'        : m.id,
                'name'      : m.name,
                'permission': 'VL,VH,VU,VD,VR,LL,LH,LU,LD,LR,C,U,D,A,R,P,EP'
            }
            for m in m_query
        ]

    else: 
        u_query = db.query(TBL_USER_LOCATION_ASSIGNMENT).\
            outerjoin(TBL_USER, TBL_USER.id == TBL_USER_LOCATION_ASSIGNMENT.user_id).\
            outerjoin(TBL_ROLE, TBL_ROLE.id == TBL_USER_LOCATION_ASSIGNMENT.role_id).\
            filter(TBL_USER_LOCATION_ASSIGNMENT.accessible_company_id==current_user.token_working_company_id).\
            filter(TBL_USER.id==current_user.id).\
            first()
        
        if not u_query: 
            return ResponseModel(
                ok        = True,
                status    = 200,
                title     = 'Permission',
                message   = 'Permission data retrieved successfully',
                data      = []
            )
        
        role_id = u_query.role_id if u_query else None

        m_query = db.query(TBL_MODULE.id, TBL_MODULE.name, TBL_ROLE_MODULE.permission).\
            outerjoin(TBL_ROLE_MODULE, TBL_ROLE_MODULE.module_id == TBL_MODULE.id).\
            outerjoin(TBL_ROLE, TBL_ROLE.id == TBL_ROLE_MODULE.parent_id).\
            filter(TBL_ROLE.id==role_id).\
            all()
        
        data = [
            {
                'id'        : m.id,
                'name'      : m.name,
                'permission': ','.join(m.permission.split(' ')) if m.permission else ''
            }
            for m in m_query
        ]
            

    return ResponseModel(
        ok        = True,
        status    = 200,
        title     = 'Permission',
        message   = 'Permission data retrieved successfully',
        data      = data
    )

@app.get("/generate-qr")
def generate_qr(
    current_user: Annotated[User, Depends(get_current_active_user)],
    db: Session = Depends(get_db),
):
    branch = db.query(TBL_BRANCH).filter(TBL_BRANCH.id == current_user.token_working_branch_id).first()

    data = {
        'app_name': 'TalentEdge',
        'company_id': current_user.token_working_company_id,
        'latlong': getattr(branch, 'lat_long', None),
    }
    data_str = json.dumps(data)  

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )
    qr.add_data(data_str)  
    qr.make(fit=True)

    img = qr.make_image(fill_color="black", back_color="white")

    buf = BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)

    return StreamingResponse(buf, media_type="image/png")


@app.post("/api/v1/users/set-language")
async def set_user_language(
    data:UserChangeLanguageSchema,
    current_user: Annotated[User, Depends(get_current_active_user)], lang: str = "kh",
    db: Session = Depends(get_db),
):
    current_user.language = data.lang
    db.add(current_user)
    db.commit()
   
    return JSONResponse({
        'ok': True,
        'status': 200,
        'title': 'User',
        "message": 'User set language successfully',
        "error": {},
        'data': {},
        # "redirect_url": "",
        "request_id": app.state.request_id
    }, status_code = 200)


"""
User change password.

Parameters:
old_password (str): The old password.
new_password (str): The new password.
new_password_confirm (str): The new password confirm.

Returns:
object
"""
@app.post("/api/v1/users/change-password")
async def user_change_password(data:UserChangePasswordSchema,
    current_user: Annotated[User, Depends(get_current_active_user)]
):
    if not verify_password(data.old_password, current_user.password):
        raise HTTPException(
            status_code=422,
            detail="Incorrect password"
        )
    if not check_valid_password(data.new_password):
        raise HTTPException(
            status_code=422,
            detail="Password is not strong. It must contain number, symbols, lowercase and uppercase letter"
        )

    if data.new_password != data.new_password_confirm:
        raise HTTPException(
            status_code=422,
            detail="Confirm password is not matched"
        )

    current_user.password = get_password_hash(data.new_password)
    db.add(current_user)
    db.commit()

    return {'message':'Password change successfully'}

@app.post("/api/v1/users/reset-pin")
async def user_reset_pin(data:UserResetPINSchema,
    current_user: Annotated[User, Depends(get_current_active_user)],
    db          : Session = Depends(get_db)
):
    if not verify_password(data.old_pin, current_user.pin):
        raise HTTPException(
            status_code=422,
            detail="Incorrect PIN"
        )
    if not check_valid_pin(data.new_pin):
        raise HTTPException(
            status_code=422,
            detail="PIN is not correct. Its lenght must be 6 digits"
        )

    if data.new_pin != data.new_pin_confirm:
        raise HTTPException(
            status_code=422,
            detail="Confirm PIN is not matched"
        )

    current_user.pin = get_password_hash(data.new_pin)
    db.add(current_user)
    db.commit()

    return {'message':'PIN reset successfully'}


@app.post("/api/v1/users/set-pin")
async def user_set_pin(data:UserSetPINSchema,
    current_user: Annotated[User, Depends(get_current_active_user)],
    db          : Session = Depends(get_db)
):
    
    if not check_valid_pin(data.new_pin):
        raise HTTPException(
            status_code=422,
            detail="PIN is not correct. Its lenght must be 6 digits"
        )

    if data.new_pin != data.new_pin_confirm:
        raise HTTPException(
            status_code=422,
            detail="Confirm PIN is not matched"
        )

    current_user.pin = get_password_hash(data.new_pin)
    db.add(current_user)
    db.commit()

    return {'message':'PIN reset successfully'}

@app.post("/api/v1/users/switch-branch")
async def user_switch_branch(
    request     : Request, 
    data        : BranchIdSchema,
    current_user: Annotated[User, Depends(get_current_active_user)],
    db          : Session = Depends(get_db),
):
    ab_query = db.query(TBL_USER_LOCATION_ASSIGNMENT).filter(TBL_USER_LOCATION_ASSIGNMENT.user_id==current_user.id, TBL_USER_LOCATION_ASSIGNMENT.accessible_company_id==current_user.token_working_company_id).all()
    access_branches = list(chain.from_iterable(
          x.accessible_branch_ids.split(',') for x in ab_query
      ))

    if check_is_superuser(db, current_user):
        b_query = db.query(TBL_BRANCH).filter(TBL_BRANCH.company_id==current_user.token_working_company_id).all()
        access_branches = [x.id for x in b_query]
    
    client_source = request.headers.get('X-Client-Source', '')

    filter = [TBL_USER_LOGIN_TOKEN.user_id == current_user.id]
    
    if client_source == 'mobile': 
        filter.append(~TBL_USER_LOGIN_TOKEN.device.ilike('%mozilla%'))
    
    if client_source == 'web': 
        filter.append(TBL_USER_LOGIN_TOKEN.device.ilike('%mozilla%'))

    ult_query = db.query(TBL_USER_LOGIN_TOKEN).filter(*filter).first()

    if not ult_query:
        raise HTTPException(
            status_code=422,
            detail="User is not logged in"
        )
    
    if not data.branch_id in access_branches:
        raise HTTPException(
            status_code=422,
            detail="Cannot switch to this branch. You do not have access to this branch"
        )
    
    ult_query.working_branch_id = data.branch_id
    db.commit()

    return {'message':'Branch switch successfully'}

@app.post("/api/v1/users/switch-company")
async def user_switch_branch(
    request     : Request,
    data        : CompanyIdSchema,
    current_user: Annotated[User, Depends(get_current_active_user)],
    db          : Session = Depends(get_db)
):
    query = db.query(TBL_USER_LOCATION_ASSIGNMENT).filter(TBL_USER_LOCATION_ASSIGNMENT.user_id == current_user.id).all()
    access_companies = [x.accessible_company_id for x in query]

    client_source = request.headers.get('X-Client-Source', '')

    filter = [TBL_USER_LOGIN_TOKEN.user_id == current_user.id]
    
    if client_source == 'mobile': 
        filter.append(~TBL_USER_LOGIN_TOKEN.device.ilike('%mozilla%'))
    
    if client_source == 'web': 
        filter.append(TBL_USER_LOGIN_TOKEN.device.ilike('%mozilla%'))

    ult_query = db.query(TBL_USER_LOGIN_TOKEN).filter(*filter).first()

    if not ult_query:
        raise HTTPException(
            status_code=422,
            detail="User is not logged in"
        )
    
    if not data.company_id in access_companies and not core_lib.check_is_superuser(db, current_user):
        raise HTTPException(
            status_code=422,
            detail="Cannot switch to this company. You do not have access to this company"
        )
    
    default_branch_id = db.query(TBL_USER_LOCATION_ASSIGNMENT).filter(TBL_USER_LOCATION_ASSIGNMENT.accessible_company_id == data.company_id).first()

    ult_query.working_company_id = data.company_id
    ult_query.working_branch_id = getattr(default_branch_id, 'default_branch_id', 'HQ')
    db.commit()

    return {'message':'Company switch successfully'}

@app.get("/api/v1/users/get-list-access-branches")
async def user_get_list_access_branches(
    current_user        : Annotated[User, Depends(get_current_active_user)],
    page                : int = Query(default=1, ge=1),
    size                : int = Query(default=10, ge=1),
    search              : str = Query(default=''),   
    lang                : str = 'en',
    db                  : Session = Depends(get_db),
    ):
    ab_query = db.query(TBL_USER_LOCATION_ASSIGNMENT).filter(
        TBL_USER_LOCATION_ASSIGNMENT.user_id==current_user.id, 
        TBL_USER_LOCATION_ASSIGNMENT.accessible_company_id==current_user.token_working_company_id,
        )
    
    total = ab_query.count()

    # Apply pagination
    result = ab_query.offset((page - 1) * size).limit(size).all()

    total_pages = max(math.ceil(total / size), 1)

    access_branches = list(chain.from_iterable(
          x.accessible_branch_ids.split(',') for x in result
      ))
    
    lang_filter = [
        TBL_BRANCH.name.ilike(f"%{search}%")
        if lang == 'en'
        else TBL_BRANCH.name_lc.ilike(f"%{search}%")
    ]
    
    branches = db.query(TBL_BRANCH.id, TBL_BRANCH.name, TBL_BRANCH.comment, TBL_BRANCH.image, TBL_BRANCH.company_id, TBL_BRANCH.phone, TBL_BRANCH.email, TBL_PROVINCE.name.label('province_name')).\
        outerjoin(TBL_PROVINCE, TBL_PROVINCE.id == TBL_BRANCH.province_id).\
        filter(*lang_filter)
    
    if not core_lib.check_is_superuser(db, current_user): 
        branches = branches.filter(TBL_BRANCH.id.in_(access_branches)).all()
    else: 
        branches = branches.filter(TBL_BRANCH.company_id==current_user.token_working_company_id).all()


    data = []

    for b in branches: 
        branches_data = {
            'id'           : getattr(b, 'id', None),
            'name'         : getattr(b, 'name', None),
            'comment'      : getattr(b, 'comment', None),
            'phone'        : getattr(b, 'phone', None),
            'email'        : getattr(b, 'email', None),
            'company_id'   : getattr(b, 'company_id', None),
            'province_name': getattr(b, 'province_name', None),
            'image'        : getattr(b, 'image', None),
            'image_link'   : f"{os.getenv('APP_URL','')}/static/images/Branch/" + getattr(b, 'image', None),
        }
        data.append(branches_data)

    return response_msg(
        title  = 'List Accessible Branches',
        msg    = 'Access branch data retrieved successfully',
        code   = 200,
        status = True,
        error  = {},
        data   = {
            'list'     : jsonable_encoder(data),
            "meta_data": {
                'total'       : total,
                'total_page'  : total_pages,
                'current_page': page,
                'size'        : size,
            },
        }
    )

@app.get("/api/v1/users/get-list-access-company")
async def user_get_list_access_branches(
    current_user    : Annotated[User, Depends(get_current_active_user)],
    page            : int = Query(default=1, ge=1),
    size            : int = Query(default=10, ge=1),
    search          : str = Query(default=''),
    lang            : str = 'en',
    db              : Session = Depends(get_db),
):
    query = db.query(TBL_USER_LOCATION_ASSIGNMENT).filter(TBL_USER_LOCATION_ASSIGNMENT.user_id == current_user.id).all()
    access_companies = [x.accessible_company_id for x in query]
    companies = db.query(
        TBL_COMPANY.id, 
        TBL_COMPANY.name, 
        TBL_COMPANY.description, 
        TBL_COMPANY.logo, 
        TBL_COMPANY.company_id, 
        TBL_COMPANY.phone, 
        TBL_COMPANY.email, 
        TBL_PROVINCE.name.label('province_name')
    ).\
    outerjoin(TBL_PROVINCE, TBL_PROVINCE.id == TBL_COMPANY.province_id)
    
    if not core_lib.check_is_superuser(db, current_user): 
        companies = companies.filter(TBL_COMPANY.id.in_(access_companies))

    total = companies.count()

    lang_filter = [
        TBL_COMPANY.name.ilike(f"%{search}%")
        if lang == 'en'
        else TBL_COMPANY.name_lc.ilike(f"%{search}%")
    ]

    # Apply pagination
    result = companies.filter(*lang_filter).offset((page - 1) * size).limit(size).all()

    data = []

    for c in result: 
        data.append({
            'id'         : getattr(c, 'id', None),
            'name'       : getattr(c, 'name', None),
            'description': getattr(c, 'description', None),
            'phone'      : getattr(c, 'phone', None),
            'email'      : getattr(c, 'email', None),
            'province'   : getattr(c, 'province_name', None),
            'company_id' : getattr(c, 'company_id', None),
            'logo'       : getattr(c, 'logo', None),
            'logo_link'  : f"{os.getenv('APP_URL','')}/static/images/Company/" + getattr(c, 'logo', None),
        })

    total_pages = max(math.ceil(total / size), 1)

    return response_msg(
        title  = 'List Accessible Companies',
        msg    = 'Access company data retrieved successfully',
        code   = 200,
        status = True,
        error  = {},
        data   = {
            'list'     : data,
            "meta_data": {
                'total'       : total,
                'total_page'  : total_pages,
                'current_page': page,
                'size'        : size,
            },
        }
    )



@app.post("/api/v1/users/set-device-token")
async def user_set_pin(data:UserDeviceTokenSchema,
    current_user: Annotated[User, Depends(get_current_active_user)],
    db          : Session = Depends(get_db)
):
    
    obj = TBL_USER_DEVICE_TOKEN(**{'user_id':current_user.id, 'token':data.token})
    db.add(obj)
    db.commit()

    return {'message':'Token set successfully'}


@app.post("/api/v1/users/register")
async def user_register(data: UserRegisterSchema):
    # print(data.dict())
    try:
        
        obj = TBL_USER(**{
                'id': str(uuid.uuid4()),
                'username': data.username,
                'email': data.email,
                'phone': data.phone,
                'password': get_password_hash(data.password),
                'is_active': 1,
                'notification': 1
            })
        db.add(obj)
        db.commit()
    except Exception as e:
        db.rollback()
        raise e

    return {'message':'User is registered successfully'}

@app.get("/api/v1/users/unauthorized-request")
async def unauthorized_request(current_user: Annotated[User, Depends(get_current_active_user)]):
    query = text(f"""
            SELECT table_name
            FROM information_schema.tables
            WHERE table_name LIKE '%unauth';
            """)
    result = db.execute(query)
    tables = [row[0] for row in result.fetchall()]
    
    tables_with_records = []
    for table in tables:
        result = db.execute(text(f"SELECT EXISTS (SELECT 1 FROM {table} LIMIT 1)"))
        has_records = result.scalar()
        if has_records:
            print(table)
            tables_with_records.append(table)
    return {'message':tables_with_records}


@app.post("/api/v1/wb/users/update-profile-photo", tags=['User'])
async def backend_user_upload_profile_photo(current_user: Annotated[User, Depends(get_current_active_user)],
    request: Request, file: UploadFile = File(...), lang: str = 'en'
):
    content_type = file.content_type
    if content_type not in ["image/jpeg", "image/png", "image/gif"]:
        raise HTTPException(status_code=400, detail="Invalid file type")

    max_file_size = 2 * 1024 * 1024  # 2MB limit

    # Get the file size (in bytes)
    file.file.seek(0, 2)
    file_size = file.file.tell()
    # move the cursor back to the beginning
    await file.seek(0)

    if file_size > max_file_size:
      return response_msg(___('use_update_profile',{},lang), ___('file_size_exceeds_the_limit',{},lang), 400, False)

    ext = os.path.splitext(file.filename)[1]
    name  = '%s%s'%(uuid.uuid4(),ext)
    
    # file_path = root_path + '/static/images/' + name
    # with open(file_path, "wb") as f:
    #     f.write(await file.read())

    img = Image.open(file.file)
    img5 = resizeimage.resize_thumbnail(img, [500, 500])
    img5.save(root_path + '/static/images/users/' + name, img.format)

    v = root_path + '/static/images/users/'+ str(current_user.photo)
    if current_user.photo and os.path.exists(v):
      os.remove(v)

    current_user.photo = name
    db.add(current_user)
    db.commit()

    return response_msg(___('use_update_profile',{},lang), ___('use_profile_has_update_successfully',{},lang), 200, True)
    
@app.get("/api/v1/wb/get-user-access-branches/query-list")
async def user_get_list_access_branches(
    current_user: Annotated[User, Depends(get_current_active_user)],
    search      : str = '',                                            # [{"field":"name","value":"an"},{"field":"name","value":"an"}]
    page        : int = 1,
    size        : int = 10,
    show_all    : bool = False,
    lang        : str = 'en',
    db          : Session = Depends(get_db)
    ):
    '''
      List data with pagination\n
      Data Format:\n
      search: [{"field":"name","value":"an"},{"field":"name","value":"an"}]
      '''
    try:
        access_branches = current_user.access_branches.split(',')
        query = db.query(
            TBL_BRANCH.id,
            TBL_BRANCH.name,
            TBL_BRANCH.name_lc,
            TBL_BRANCH.phone,
            TBL_BRANCH.email
        ).filter(TBL_BRANCH.id.in_(access_branches))

        # Filter
        if search:
            search_filters = []
            for item in json.loads(search):
                field = item.get("field")
                value = item.get("value")
                if field and value:
                    search_filters.append(getattr(TBL_BRANCH, field).ilike(f"%{value}%"))
                    
            if search_filters:
                query = query.filter(or_(*search_filters))

        total_records = query.count()

        if not show_all:
            offset = (page - 1) * size
            query = query.offset(offset).limit(size)

        branches = query.all()

        return render_detail(
            status=True,
            title='User Access branch',
            module='lists',
            message='Data retrieved successfully',
            data=jsonable_encoder(branches),
            total_record=total_records,
            offset=offset,
            limit=size if not show_all else total_records,
        )
    except Exception as e:
        return render_detail(
            status=False,
            title='User Access branch',
            module='lists',
            message=str(e),
            data=[],
            total_record=0,
            offset=0,
            limit=1,
        )

@app.get("/api/v1/users/dashboard-cards")
async def get_user_dashboard_cards(
    current_user: Annotated[User, Depends(get_current_active_user)],
    db          : Session = Depends(get_db)
):
    """
    Retrieve the dashboard cards for the current active user.
    This endpoint fetches the dashboard cards associated with the current active user
    by querying the database and joining the necessary tables.
    Args:
        current_user (User): The current active user obtained from the dependency injection.
    Returns:
        dict: A dictionary containing the status, title, message, module, and the retrieved data.
    """
    dashboards = db.query(
        TBL_DASHBOARD_ITEM.id,
        TBL_DASHBOARD_ITEM.name,
        TBL_DASHBOARD_ITEM.dashboard_card,
        TBL_DASHBOARD_ITEM.order,
        TBL_DASHBOARD_ITEM.width).\
        join(TBL_DASHBOARDS, TBL_DASHBOARDS.id==TBL_DASHBOARD_ITEM.parent_id).\
        join(TBL_USER, TBL_USER.dashboard_id==TBL_DASHBOARDS.id).\
        filter(TBL_USER.id==current_user.id).all()
        
    return_data = dict(
        status       = True,
        title        = 'User',
        message      = 'Data was retrieved successfully',
        module       = 'User',
        data         = jsonable_encoder(dashboards),
    )
    
    return return_data