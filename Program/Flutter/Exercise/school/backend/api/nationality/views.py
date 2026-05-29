from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *
from ..village.views import response_data
from core.lib import get_module_id, get_action_button, getLang as __

class CUSTOM_CRUDAPI(CRUDAPI):
    query_fields = ['description']

    def get_header(self):
        return [
            {"field": "id", "text": "ID", "width": "10%", "align": "center", "sortable": True, "searchable": True},
            {"field": "description", "text": "Description", "width": "40%", "align": "left", "sortable": False, "searchable": True},
            {"field": "description_lc", "text": "Description(Local)"},
        ]
    def get_form(self, lang):
        return form_data(lang)

crud = CUSTOM_CRUDAPI('Nationality','nationality', TBL_NATIONALITY,{},schema=NationalitySchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Nationality'])

def form_data(lang):
    
    new_id = get_module_id("Nationality")
    url = "/v1/wb/nationality"
    title =  __("nationality", {}, lang)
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
                "name": "ID",
                "remote_url_for": "",
                "required": "*",
                "set_visible": False,
                "set_width": 4,
                "type": "TextField"
        },
        # Description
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
        # Description Local 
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
                "required": "*",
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
                "action": get_action_button(lang, url, new_id)
            }
        },
        "redirect_url": "",
        "request_id": new_id
    }

