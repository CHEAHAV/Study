from api.principal.models import TBL_PRINCIPAL
from .models import *
from .schemas import *
from core.db import db
from core.crud_api import CRUDAPI
from lib.join_helper import JoinHelper
from main import app


class TEACHER_CRUDAPI(CRUDAPI):
    query_fields = ['name']
    list_all = True

    def get_header(self):
        return [
            {"field": "id", "text" : "ID",},
            {"field": "fullname","text" : "Full Name",},
            {"field": "fullname_lc","text" : "Full Name (Local)",},
            {"field": "age","text" : "Age",},
            {"field": "address","text" : "Address",},
            {"field": "phone_number","text" : "Phone Number",},
            {"field": "email","text" : "Email",},
            {"field": "password","text" : "Password",},
            {"field": "school_name","text" : "School Name",},
            {"field": "school_address","text" : "School Address",},
            {"field": "principal_id","text" : "Principal ID", },
            {"field": "fullname", "text": "Principal", "model": TBL_PRINCIPAL, "label": "principal_fullname"},
        ]
     
    """ def get_list_query(self, model): 
        return db.query(model).outerjoin(TBL_PRINCIPAL, TBL_PRINCIPAL.id == model.principal_id) """
    
    def get_list_query(self, model):
        return (JoinHelper(db, model)
                .outerjoin(TBL_PRINCIPAL, TBL_PRINCIPAL.id == model.principal_id)
                .get_query())
    

crud = TEACHER_CRUDAPI('Teacher', 'teachers', TBL_TEACHER, {}, schema=TeacherSchema)
crud.init_route()
app.include_router(crud.router, prefix = '/api/v1', tags = ["Teacher"])

