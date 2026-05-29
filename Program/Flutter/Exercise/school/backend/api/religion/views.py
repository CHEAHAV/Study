from main import app
from core.crud_api import *
from .models import TBL_RELIGION
from .schemas import *


class RELIGION_CRUDAPI(CRUDAPI):
    query_fields = ['name']
    def get_header(self):
        return [
            {"field": "id", "title": "ID"},
            {"field": "name", "title": "Name"}, 
            {"field": "name_lc", "title": "Name (Local)"}         
        ]


crud = RELIGION_CRUDAPI('Religion', 'religion', TBL_RELIGION, {}, schema=ReligionSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Religion'])
