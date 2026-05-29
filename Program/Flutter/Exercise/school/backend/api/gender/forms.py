from core.lib import get_module_id, getLang as __
from main import app
from lib.render_api import get_action_button

def get_new_form(lang, url):
	"""
		ID : uuid
		name : TextField
		name lc : TextField
	"""
	new_id = get_module_id("Gender")
	title = __("gender", {}, lang)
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
		# Name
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
		# Name Local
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
			"default": record['description'],
			"disabled": not is_view_edit,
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
		# Name Local
		{
			"choices": [],
			"default": record['description_lc'],
			"disabled": not is_view_edit,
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
	title = __("gender", {}, lang)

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