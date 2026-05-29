from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *

class CUSTOM_CRUDAPI(CRUDAPI):
  query_fields = ['name']
        
  def get_header(self):
    return [
        {"field": "id", "text": "ID"},
        {"field": "name", "text": "Name"},
        {"field": "overdue_from", "text": "Overdue From"},
        {"field":"overdue_to", "text":"Overdue To"},
        {"field":"rate", "text":"Overdue Rate"},
        {"field":"chart_of_account_id", "text":"Chart of Account"},
    ]

crud = CUSTOM_CRUDAPI('Provision','provisions', TBL_PROVISION,{},schema=ProvisionSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Provision'])
