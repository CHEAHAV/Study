from main import app
from core.crud_api import *
from .models import *
from .schemas import *
from core.lib 	 		import getLang as __ ,get_module_id

class CUSTOM_CRUDAPI(CRUDAPI):
    query_fields = ['description']
    def get_header(self):
        return [
                {"field": "id", "text": "ID", "width": "20%", "align": "center", "sortable": True, "searchable": True},
                {"field": "description", "text": "Description", "width": "30%", "align": "left", "sortable": False, "searchable": True},
                {"field": "description_lc", "text": "Description(Local)", "width": "30%", "align": "left", "sortable": False, "searchable": True},
            ]
    def get_form(self, lang):
        return form_data(lang)

crud = CUSTOM_CRUDAPI('MaritalStatus', 'marital-status',
               TBL_MARITAL_STATUS, {}, schema=MaritalStatusSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Marital Status'])

def form_data(lang):
    """
        description : TextField
        description_lc : TextField
        order : Integer
        active : selectfield
    """
    new_id = get_module_id("MaritalStatus")
    url = "/v1/wb/marital-status"
    title =  __("MaritalStatus", {}, lang)
    field = [
                # ID 
                {
                    "choices": [],
                    "default": new_id,
                    "disabled": True,
                    "file": {},
                    "hot_field": [],
                    "hot_select_field": [],
                    "label": __("id", {}, lang),
                    "description": "",
                    "money_field": {},
                    "name": "id",
                    "remote_url_for": "",
                    "required": "*",
                    "set_visible": False,
                    "set_width": 4,
                    "type": "TextField"
                },
                # description
                {
                    "choices": [],
                    "default": "",
                    "disabled": False,
                    "file": {},
                    "hot_field": [],
                    "hot_select_field": [],
                    "label": __("description", {}, lang),
                    "description": "",
                    "money_field": {},
                    "name": "description",
                    "remote_url_for": "",
                    "required": "*",
                    "set_visible": False,
                    "set_width": 4,
                    "type": "TextField"
                },
                # description Local 
                {
                    "choices": [],
                    "default": "",
                    "disabled": False,
                    "file": {},
                    "hot_field": [],
                    "hot_select_field": [],
                    "label": __("description_lc", {}, lang),
                    "description": "",
                    "money_field": {},
                    "name": "description_lc",
                    "remote_url_for": "",
                    "required": "",
                    "set_visible": False,
                    "set_width": 4,
                    "type": "TextField"
                },
                # Order 
                {
                    "choices": [],
                    "default": 0,
                    "disabled": False,
                    "file": {},
                    "hot_field": [],
                    "hot_select_field": [],
                    "label": __("order", {}, lang),
                    "description": "",
                    "money_field": {},
                    "name": "order",
                    "remote_url_for": "",
                    "required": "",
                    "set_visible": False,
                    "set_width": 4,
                    "type": "IntegerField"
                },
                # Active
                {
                    "choices": [
                        {
                            "label": __("True", {}, lang),
                            "value": True
                        },
                        {
                            "label": __("False", {}, lang),
                            "value": False
                        },
                    ],
                    "default": True,
                    "disabled": False,
                    "file": {},
                    "hot_field": [],
                    "hot_select_field": [],
                    "label": __("active", {}, lang),
                    "description": "",
                    "money_field": {},
                    "name": "active",
                    "remote_url_for": "",
                    "required": "*",
                    "set_visible": False,
                    "set_width": 4,
                    "type": "SelectField"
                }
              ]
    return {
            "ok": True,
            "status": 200,
            "title":title,
            "message": "",
            "error": {},
            "data": {
                "form": {
                    "tab": [
                        {
                            "field": field,
                            "index": "0",
                            "multi_value": False,
                            "title": "General"
                        }
                    ]
                },
                "meta_data": {
                    "record_id": new_id,
                    "action": [
                        {
                            "color": "#FFFFFF",
                            "icon": "",
                            "text": __("save_record", {}, lang),
                            "method": "post",
                            "url": f"{url}"
                        },
                        {
                            "color": "#FF0000",
                            "icon": "",
                            "text": __("edit", {}, lang),
                            "method": "get",
                            "url": f"{url}/live/{new_id}"
                        },
                        {
                            "color": "#00FF00",
                            "icon": "undo",
                            "text": __("delete", {}, lang),
                            "method": "get",
                            "url": f"{url}/deleted/{new_id}"
                        }
                    ]
                }
            },
            "redirect_url": "",
            "request_id": new_id
        }
