from main import app, Body
from core.crud_api import *
from ..province.models import *
from ..country.models import *
from ..commune.models import *
from ..district.models import *
from .models import *
from .schemas import *
from lib.render_api     import *

class VILLAGE_CRUDAPI(CRUDAPI):
  query_fields = ['name']
  
  def get_list_live_obj(self):
    return db.query(TBL_VILLAGE).join(TBL_COMMUNE, TBL_COMMUNE.id==TBL_VILLAGE.commune_id)
  
  def get_list_unauth_obj(self):
    return db.query(TBL_VILLAGE_UNAUTH).join(TBL_COMMUNE, TBL_COMMUNE.id==TBL_VILLAGE_UNAUTH.commune_id)
  
  def get_list_history_obj(self):
    return db.query(TBL_VILLAGE_HISTORY).join(TBL_COMMUNE, TBL_COMMUNE.id==TBL_VILLAGE_HISTORY.commune_id)
  
  def get_list_deleted_obj(self):
    return db.query(TBL_VILLAGE_DELETED).join(TBL_COMMUNE, TBL_COMMUNE.id==TBL_VILLAGE_DELETED.commune_id)
  
  def get_list_rejected_obj(self):
    return db.query(TBL_VILLAGE_REJECTED).join(TBL_COMMUNE, TBL_COMMUNE.id==TBL_VILLAGE_REJECTED.commune_id)
  
  

  def get_header(self):
    return [
        {"field": "id", "text": "ID", "width": "20%", "align": "center", "sortable": True, "searchable": True},
        {"field": "name", "text": "Name", "width": "20%", "align": "left", "sortable": False, "searchable": True},
        {"field": "name_lc", "text": "Name (Local)", "width": "20%", "align": "left", "sortable": False, "searchable": True},
        {"field": "commune_id"},
        {"field": "name", "text": "Commune Name", "model": TBL_COMMUNE, "label": "commune_name"},
        {"field": "name_lc", "text": "Commune Name (Local)", "model": TBL_COMMUNE, "label": "commune_name_lc"},
      ]
  # def get_form(self, lang, url='', data=None, is_view_edit=False):
  #   if data:
  #     return get_view_form(lang, "/v1%s" % url, data, is_view_edit)

  #   return get_new_form(lang, "/v1%s" % url)

crud = VILLAGE_CRUDAPI('Village', 'villages', TBL_VILLAGE, {}, schema=VillageSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Village'])

def response_data(title, obj, lang):
    return {
        'ok': True,
        'status': 200,
        'title': title,
        "message": core_lib.getLang('data_retrieved_successful', lang=lang),
        "error": {},
        'data': {
          title.lower(): jsonable_encoder(obj.all()),
          "meta_data": {
            'header': [],
            'total': obj.count(),
            'total_page': 1,
            'current_page': 1,
            'size': obj.count()
          },
        },
        "redirect_url": "",
        "request_id": app.state.request_id
    }

@app.get('/v1/wb/get-commune-list',tags=['Commune'])
def remote_commune(q:str='',lang:str='kh'):
  data = []
  if q: 
    search = f"%{q}%"
    district_obj = db.query(
          TBL_COMMUNE.id,
          case([(lang == 'kh', TBL_COMMUNE.name_lc)],else_= TBL_COMMUNE.name).label('name')
        ).filter(
          or_(
            TBL_COMMUNE.name.ilike(search),
            TBL_COMMUNE.name_lc.ilike(search)
          )
        ).all()
    data = [ {"label":item.name, "value":item.id} for item in district_obj]
  return data 

@app.get("/v1/wb/get-all-provinces", tags=['Village'])
async def get_all_provinces(country_id, current_user: Annotated[User, Depends(get_current_active_user)], lang:str='kh'):
    if lang == 'kh':
        obj = db.query(TBL_PROVINCE.id, TBL_PROVINCE.name_lc.label('name')).filter(TBL_PROVINCE.country_id==country_id)
    else:
        obj = db.query(TBL_PROVINCE.id, TBL_PROVINCE.name).filter(TBL_PROVINCE.country_id==country_id)

    return response_data('Province', obj, lang)


@app.get("/v1/wb/get-district-by-province", tags=['Village'])
async def get_district_by_province(id: str, current_user: Annotated[User, Depends(get_current_active_user)]):
    if lang == 'kh':
        obj = db.query(TBL_DISTRICT.id, TBL_DISTRICT.name_lc.label('name')).filter(TBL_DISTRICT.province_id==id)
    else:
        obj = db.query(TBL_DISTRICT.id, TBL_DISTRICT.name).filter(TBL_DISTRICT.province_id==id)

    return response_data('District', obj, lang)


@app.get("/v1/wb/get-commune-by-district", tags=['Village'])
async def get_commune_by_district(id: str, current_user: Annotated[User, Depends(get_current_active_user)]):
    if lang == 'kh':
        obj = db.query(TBL_COMMUNE.id, TBL_COMMUNE.name_lc.label('name')).filter(TBL_COMMUNE.district_id==id)
    else:
        obj = db.query(TBL_COMMUNE.id, TBL_COMMUNE.name).filter(TBL_COMMUNE.district_id==id)

    return response_data('Commune', obj, lang)


@app.get("/v1/wb/get-village-by-commune", tags=['Village'])
async def get_village_by_commune(id: str, current_user: Annotated[User, Depends(get_current_active_user)]):
    if lang == 'kh':
        obj = db.query(TBL_VILLAGE.id, TBL_VILLAGE.name_lc.label('name')).filter(TBL_VILLAGE.commune_id==id)
    else:
        obj = db.query(TBL_VILLAGE.id, TBL_VILLAGE.name).filter(TBL_VILLAGE.commune_id==id)

    return response_data('Village', obj, lang)
