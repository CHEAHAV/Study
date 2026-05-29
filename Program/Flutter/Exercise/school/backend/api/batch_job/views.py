from main import app
from core.crud_api import *
from .models import *
from .schemas import *

class BATCH_JOB_CRUD_API(CRUDAPI):
    query_fields = ['tool_name']
    list_all = True
    
    def get_header(self):
        return [
            {"field": "id", "text": "ID"},
            {"field": "tool_name", "text": "Tool Name"},
            {"field": "description", "text": "Description"},
            {"field": "enable", "text": "Enable"},
            {"field": "order", "text": "Order"},
        ]

crud = BATCH_JOB_CRUD_API('BatchJob', 'batch-job', TBL_BATCH_JOB, {}, schema=BatchJobSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Batch Job'])


