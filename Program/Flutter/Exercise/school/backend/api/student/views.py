from api.teacher.models import TBL_TEACHER
from .schemas import *
from .models import *
from core.crud_api import CRUDAPI
from lib.join_helper import JoinHelper
from main import app


class STUDENT_CRUDAPI(CRUDAPI):
    query_fields = ['name']
    list_all = True

    def get_header(self):
        return [
            {"field": "id","text" : "ID",},
            {"field": "fullname","text" : "Full Name",},
            {"field": "fullname_lc","text" : "Full Name (Local)",},
            {"field": "age","text" : "Age",},
            {"field": "address","text" : "Address",},
            {"field": "phone_number","text" : "Phone Number",},
            {"field": "school_name","text" : "School Name",},
            {"field": "school_address","text" : "School Address",},
            {"field": "teacher_id","text" : "Teacher ID" },
            {"field" : "fullname", "text" : "Teacher", "model" : TBL_TEACHER, "label" : "teacher_fullname"}
        ]
    
    def get_list_query(self, model):
        return (JoinHelper(self.db, model)
                .outerjoin(TBL_TEACHER, TBL_TEACHER.id == model.teacher_id)
                .get_query()
                )
    
    
crud = STUDENT_CRUDAPI('Student', 'students', TBL_STUDENT, {}, schema=StudentSchema)
crud.init_route()
app.include_router(crud.router, prefix = '/api/v1', tags = ["Student"])

