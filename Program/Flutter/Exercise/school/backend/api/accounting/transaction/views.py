from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *

class CUSTOM_CRUDAPI(CRUDAPI):
  query_fields = ['id','description']
        
  def get_header(self):
    return [
        {"field": "id", "text": "ID"},
        {"field": "description", "text": "Description"},
        {"field": "description_lc", "text": "Description(LC)"},
    ]

crud = CUSTOM_CRUDAPI('Transaction','transactions', TBL_TRANSACTION,{},schema=TransactionSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Transaction'])
