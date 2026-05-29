from main import app
from core.crud_api import *
from ..district.models import TBL_DISTRICT
from .models import *
from .schemas import *

class CUSTOM_CRUDAPI(CRUDAPI):
  query_fields = ['name']
  list_by_access_branches = True
  
  def get_list_live_obj(self):
    return db.query(TBL_COMMUNE).join(TBL_DISTRICT, TBL_DISTRICT.id==TBL_COMMUNE.district_id)
  
  def get_list_unauth_obj(self):
    return db.query(TBL_COMMUNE_UNAUTH).join(TBL_DISTRICT, TBL_DISTRICT.id==TBL_COMMUNE_UNAUTH.district_id)
  
  def get_list_history_obj(self):
    return db.query(TBL_COMMUNE_HISTORY).join(TBL_DISTRICT, TBL_DISTRICT.id==TBL_COMMUNE_HISTORY.district_id)
  
  def get_list_deleted_obj(self):
    return db.query(TBL_COMMUNE_DELETED).join(TBL_DISTRICT, TBL_DISTRICT.id==TBL_COMMUNE_DELETED.district_id)
  
  def get_list_rejected_obj(self):
    return db.query(TBL_COMMUNE_REJECTED).join(TBL_DISTRICT, TBL_DISTRICT.id==TBL_COMMUNE_REJECTED.district_id)
  
  

  def get_header(self):
    return [
        {"field": "id", "text": "ID"},
        {"field": "name", "text": "Name",},
        {"field": "name_lc", "text": "Name (Local)",},
        {"field": "district_id"},
        {"field": "name", "text": "District Name", "model": TBL_DISTRICT, "label": "district_name"},
        {"field": "name_lc", "text": "District Name (Local)", "model": TBL_DISTRICT, "label": "district_name_lc"},
      ]
  # def get_form(self, lang, url='', data=None, is_view_edit=False):
  #   if data:
  #     return get_view_form(lang, "/v1%s" % url, data, is_view_edit)

  #   return get_new_form(lang, "/v1%s" % url)
    

crud = CUSTOM_CRUDAPI('Commune', 'communes', TBL_COMMUNE, {}, schema=CommuneSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Commune'])


@app.get('/v1/get-district-list',tags=['Commune'])
def remote_district(q:str='',lang:str='kh'):
  data = []
  if q: 
    search = f"%{q}%"
    district_obj = db.query(
          TBL_DISTRICT.id,
          case([(lang == 'kh', TBL_DISTRICT.name_lc)],else_= TBL_DISTRICT.name).label('name')
        ).filter(
          or_(
            TBL_DISTRICT.name.ilike(search),
            TBL_DISTRICT.name_lc.ilike(search)
          )
        ).all()
    data = [ {"label":item.name, "value":item.id} for item in district_obj]
  return data 