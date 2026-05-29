from core.lib import get_module_id, getLang as __
from main import app
from lib.render_api import get_action_button



def get_new_form(lang, url):
  """
    description : TextField
    description_lc : TextField
    image : DocumentField
  """
  new_id = get_module_id("District")
  title  = __("district", {}, lang)
  fields = [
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
    # name
    {
      "choices": [],
      "default": "",
      "disabled": False,
      "file": {},
      "hot_field": [],
      "hot_select_field": [],
      "label": __("name", {}, lang),
      "description": "",
      "money_field": {},
      "name": "name",
      "remote_url_for": "",
      "required": "*",
      "set_visible": False,
      "set_width": 4,
      "type": "TextField"
    },
    # name Local 
    {
      "choices": [],
      "default": "",
      "disabled": False,
      "file": {},
      "hot_field": [],
      "hot_select_field": [],
      "label": __("name_lc", {}, lang),
      "description": "",
      "money_field": {},
      "name": "name_lc",
      "remote_url_for": "",
      "required": "",
      "set_visible": False,
      "set_width": 4,
      "type": "TextField"
    },
    # Order
    {
      "choices": [],
      "default": record['order'],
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
    {
      "choices": [],
      "default": '',
      "disabled": False,
      "file": {},
      "hot_field": [],
      "hot_select_field": [],
      "label": __("district", {}, lang),
      "description": "",
      "money_field": {},
      "name": "district_id",
      "remote_url_for": "/v1/wb/get-district-list",
      "required": "",
      "set_visible": False,
      "set_width": 4,
      "type": "SelectField"
    },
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
            "field": fields,
            "index": "0",
            "multi_value": False,
            "title": "General"
          }
        ]
      },
      "meta_data": {
        "record_id": new_id,
        "action": get_action_button(False, lang, '', url)
      }
    },
    "redirect_url": "",
    "request_id": new_id
  }


def get_view_form(lang, url, data, is_view_edit):
  record = data['data']
  field = [
    # ID
    {
      "choices": [],
      "default": record['id'],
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
    # Name
    {
      "choices": [],
      "default": record['name'],
      "disabled": not is_view_edit,
      "file": {},
      "hot_field": [],
      "hot_select_field": [],
      "label": __("name", {}, lang),
      "description": "",
      "money_field": {},
      "name": "name",
      "remote_url_for": "",
      "required": "*",
      "set_visible": False,
      "set_width": 4,
      "type": "TextField"
    },
    # Name Local
    {
      "choices": [],
      "default": record['name_lc'],
      "disabled": not is_view_edit,
      "file": {},
      "hot_field": [],
      "hot_select_field": [],
      "label": __("name_lc", {}, lang),
      "description": "",
      "money_field": {},
      "name": "name_lc",
      "remote_url_for": "",
      "required": "*",
      "set_visible": False,
      "set_width": 4,
      "type": "TextField"
    },
    # Order
    {
      "choices": [],
      "default": record['order'],
      "disabled": not is_view_edit,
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
    {
      "choices": [],
      "default": '',
      "disabled": not is_view_edit,
      "file": {},
      "hot_field": [],
      "hot_select_field": [],
      "label": __("district", {}, lang),
      "description": "",
      "money_field": {},
      "name": "district_id",
      "remote_url_for": "/v1/wb/get-district-list",
      "required": "",
      "set_visible": False,
      "set_width": 4,
      "type": "SelectField"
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
      "default": record['active'],
      "disabled": not is_view_edit,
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

  title = __("district", {}, lang)

  return {
    "ok": True,
    "status": 200,
    "title": title,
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
        "record_id": record['id'],
        "action": get_action_button(is_view_edit, lang, record['id'], url)
      }
    },
    "redirect_url": "",
    "request_id": app.state.request_id
  }

