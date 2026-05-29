from main import app
from core.crud_api import CRUDAPI
from .models import *
from .schemas import *


class PRINCIPAL_CRUDAPI(CRUDAPI):
    query_fields = ['name']
    list_all = True
    
    def get_header(self):
        return [
            {"field": "id","text" : "ID",},
            {"field": "fullname","text" : "Full Name",},
            {"field": "fullname_lc","text" : "Full Name (Local)",},
            {"field": "address","text" : "Address",},
            {"field": "phone_number","text" : "Phone Number",},
            {"field": "email","text" : "Email",},
            {"field": "password","text" : "Password",},
            {"field": "school_name","text" : "School Name",},
            {"field": "school_address","text" : "School Address",}
        ]
    
    
crud = PRINCIPAL_CRUDAPI('Principal', 'principals', TBL_PRINCIPAL, {}, schema=PrincipalSchema)
crud.init_route()
app.include_router(crud.router, prefix = '/api/v1', tags = ["Principal"])
    
