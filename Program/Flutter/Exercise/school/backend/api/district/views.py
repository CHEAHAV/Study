from main import app, Body
from core.crud_api import *
from lib.render_api import response_data
from ..province.models import TBL_PROVINCE
from .models import *
from .schemas import *
from .forms import get_new_form, get_view_form

from core.lib import get_url_image, getLang as __ ,get_module_id

class CUSTOM_CRUDAPI(CRUDAPI):
  query_fields = ['name']
  # list_all = True
  
  def get_list_live_obj(self):
    return db.query(TBL_DISTRICT).join(TBL_PROVINCE, TBL_PROVINCE.id==TBL_DISTRICT.province_id) # type: ignore
  
  def get_list_unauth_obj(self):
    return db.query(TBL_DISTRICT_UNAUTH).join(TBL_PROVINCE, TBL_PROVINCE.id==TBL_DISTRICT_UNAUTH.province_id) # type: ignore
  
  def get_list_history_obj(self):
    return db.query(TBL_DISTRICT_HISTORY).join(TBL_PROVINCE, TBL_PROVINCE.id==TBL_DISTRICT_HISTORY.province_id) # type: ignore
  
  def get_list_deleted_obj(self):
    return db.query(TBL_DISTRICT_DELETED).join(TBL_PROVINCE, TBL_PROVINCE.id==TBL_DISTRICT_DELETED.province_id) # type: ignore
  
  def get_list_rejected_obj(self):
    return db.query(TBL_DISTRICT_REJECTED).join(TBL_PROVINCE, TBL_PROVINCE.id==TBL_DISTRICT_REJECTED.province_id) # type: ignore
  


  def get_header(self):
    
    return [
        {"field": "id", "text": "ID", "width": "20%", "align": "center", "sortable": True, "searchable": True},
        {"field": "name", "text": "Name", "width": "20%", "align": "left", "sortable": False, "searchable": True},
        {"field": "name_lc", "text": "Name (Local)", "width": "20%", "align": "left", "sortable": False, "searchable": True},
        {"field": "province_id"},
        {"field": "name", "text": "Province", "model": TBL_PROVINCE, "label": "province_name"},
      ]
  def get_form(self, lang, url='', data=None, is_view_edit=False): # type: ignore
    if data:
      return get_view_form(lang, "/v1%s" % url, data, is_view_edit)

    return get_new_form(lang, "/v1%s" % url)


crud = CUSTOM_CRUDAPI('District', 'districts', TBL_DISTRICT, {}, schema=DistrictSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['District'])


@app.get("/v1/wb/get-province-list", tags=['District'])
async def get_province_list(current_user: Annotated[User, Depends(get_current_active_user)], q:str='', lang:str='kh'):
    if q=='':
      return []

    if lang == 'kh':
        obj = db.query(TBL_PROVINCE.id.label('value'), TBL_PROVINCE.name_lc.label('label')).\
              filter(or_(
                TBL_PROVINCE.id.ilike("%{}%".format(q)),
                TBL_PROVINCE.name.ilike("%{}%".format(q)),
                TBL_PROVINCE.name_lc.ilike("%{}%".format(q))
                )
              ) # type: ignore
    else:
        obj = db.query(TBL_PROVINCE.id.label('value'), TBL_PROVINCE.name.label('label')).\
              filter(or_(
                TBL_PROVINCE.id.ilike("%{}%".format(q)),
                TBL_PROVINCE.name.ilike("%{}%".format(q)),
                TBL_PROVINCE.name_lc.ilike("%{}%".format(q))
                )
              ) # type: ignore

    return response_data('Province', obj, lang)


# def form_data(lang):
#   """
#     id  : TextField
#     name : TextField
#     name_lc : TextField
#     province_id : selectfield
#     order : Integer
#     active : selectfield
#   """
#   new_id = get_module_id("District")
#   url = "/v1/wb/districts"
#   title =  __("District", {}, lang)
  
#   # Choices
#   province_obj = db.query(
#             TBL_PROVINCE.id,
#             case([(lang == 'kh', TBL_PROVINCE.name_lc)],else_= TBL_PROVINCE.name).label('name')
#             ).filter(TBL_PROVINCE.active==True,TBL_PROVINCE.country_id=='1').all()

#   field = [
#         # ID 
#         {
#           "choices": [],
#           "default": new_id,
#           "disabled": True,
#           "file": {},
#           "hot_field": [],
#           "hot_select_field": [],
#           "label": __("id", {}, lang),
#           "description": "",
#           "money_field": {},
#           "name": "id",
#           "remote_url_for": "",
#           "required": "*",
#           "set_visible": False,
#           "set_width": 4,
#           "type": "TextField"
#         },
#         # name
#         {
#           "choices": [],
#           "default": "",
#           "disabled": False,
#           "file": {},
#           "hot_field": [],
#           "hot_select_field": [],
#           "label": __("name", {}, lang),
#           "description": "",
#           "money_field": {},
#           "name": "name",
#           "remote_url_for": "",
#           "required": "*",
#           "set_visible": False,
#           "set_width": 4,
#           "type": "TextField"
#         },
#         # name Local 
#         {
#           "choices": [],
#           "default": "",
#           "disabled": False,
#           "file": {},
#           "hot_field": [],
#           "hot_select_field": [],
#           "label": __("name_lc", {}, lang),
#           "description": "",
#           "money_field": {},
#           "name": "name_lc",
#           "remote_url_for": "",
#           "required": "",
#           "set_visible": False,
#           "set_width": 4,
#           "type": "TextField"
#         },
#         # province id 
#         {
#           "choices": [
#                 {"label": item.name,"value": item.id} for item in province_obj
#                 ],
#           "default": "",
#           "disabled": False,
#           "file": {},
#           "hot_field": [],
#           "hot_select_field": [],
#           "label": __("name_lc", {}, lang),
#           "description": "",
#           "money_field": {},
#           "name": "name_lc",
#           "remote_url_for": "",
#           "required": "",
#           "set_visible": False,
#           "set_width": 4,
#           "type": "TextField"
#         },
#         # Order 
#         {
#           "choices": [],
#           "default": 0,
#           "disabled": False,
#           "file": {},
#           "hot_field": [],
#           "hot_select_field": [],
#           "label": __("order", {}, lang),
#           "description": "",
#           "money_field": {},
#           "name": "order",
#           "remote_url_for": "",
#           "required": "",
#           "set_visible": False,
#           "set_width": 4,
#           "type": "IntegerField"
#         },
#         # Active
#         {
#           "choices": [
#             {
#               "label": __("True", {}, lang),
#               "value": True
#             },
#             {
#               "label": __("False", {}, lang),
#               "value": False
#             },
#           ],
#           "default": True,
#           "disabled": False,
#           "file": {},
#           "hot_field": [],
#           "hot_select_field": [],
#           "label": __("active", {}, lang),
#           "description": "",
#           "money_field": {},
#           "name": "active",
#           "remote_url_for": "",
#           "required": "*",
#           "set_visible": False,
#           "set_width": 4,
#           "type": "SelectField"
#         }
#         ]
#   return {
#       "ok": True,
#       "status": 200,
#       "title":title,
#       "message": "",
#       "error": {},
#       "data": {
#         "form": {
#           "tab": [
#             {
#               "field": field,
#               "index": "0",
#               "multi_value": False,
#               "title": "General"
#             }
#           ]
#         },
#         "meta_data": {
#           "record_id": new_id,
#           "action": [
#             {
#               "color": "#FFFFFF",
#               "icon": "",
#               "text": __("save_record", {}, lang),
#               "method": "post",
#               "url": f"{url}"
#             },
#             {
#               "color": "#FF0000",
#               "icon": "",
#               "text": __("edit", {}, lang),
#               "method": "get",
#               "url": f"{url}/live/{new_id}"
#             },
#             {
#               "color": "#00FF00",
#               "icon": "undo",
#               "text": __("delete", {}, lang),
#               "method": "get",
#               "url": f"{url}/deleted/{new_id}"
#             }
#           ]
#         }
#       },
#       "redirect_url": "",
#       "request_id": new_id
#     }
