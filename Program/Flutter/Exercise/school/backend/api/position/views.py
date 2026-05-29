from main import app
from core.crud_api import *
from .models import *
from .schemas import *


class CUSTOM_CRUDAPI(CRUDAPI):
    query_fields = ['description']
    def get_header(self):
        return [
            {"field": "id", "text": "ID", "width": "5%", "align": "center", "sortable": True, "searchable": True},
            {"field": "description", "text": "Description", "width": "20%", "align": "left", "sortable": False, "searchable": True},
            {"field": "description_lc", "text": "Description(LC)", "width": "20%", "align": "left", "sortable": False, "searchable": True},          
        ]


crud = CUSTOM_CRUDAPI('Position', 'position', TBL_POSITION, {}, schema=PositionSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Position'])
