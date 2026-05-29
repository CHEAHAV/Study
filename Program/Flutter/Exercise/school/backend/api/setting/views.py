from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *


crud = CRUDAPI('Setting','settings', TBL_SETTING,{},schema=SettingSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Setting'])
