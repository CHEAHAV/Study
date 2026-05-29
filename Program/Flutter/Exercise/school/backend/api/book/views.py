
from .models import *
from .schemas import *
from api.student.models import TBL_STUDENT
from core.crud_api import CRUDAPI
from lib.join_helper import JoinHelper
from main import app


class BOOK_CRUDAPI(CRUDAPI):
    query_fields = ['name']
    list_all = True

    def get_header(self):
        return [
            {"field": "id","text" : "ID",},
            {"field": "name","text" : "Name",},
            {"field": "name_lc","text" : "Name (Local)",},
            {"field": "student_id","text" : "Student ID",},
            {"field" : "fullname", "text" : "Book", "model" : TBL_STUDENT, "label" : "student_fullname"}
        ]
    
    def get_list_query(self, model):
        return (
            JoinHelper(self.db, model)
            .outerjoin(TBL_STUDENT, TBL_STUDENT.id == model.student_id)
            .get_query()
        )
    
crud = BOOK_CRUDAPI('Book', 'books', TBL_BOOK, {}, schema = BookSchema)
crud.init_route()
app.include_router(crud.router, prefix = '/api/v1', tags = ["Book"])


