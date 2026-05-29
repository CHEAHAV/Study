from main 				import app
from core.crud_api 		import *
from .models 			import *
from .schemas 			import *
from lib.render_api 	import *
from core.lib 	 		import getLang as __ ,get_module_id
from .forms import get_new_form, get_view_form

class CUSTOM_CRUDAPI(CRUDAPI):
    query_fields = ['description']
    list_all = True
    def get_header(self):
        return [
                {"field": "id", "text": "ID", "width": "20%", "align": "center", "sortable": True, "searchable": True},
                {"field": "description", "text": "Description", "width": "30%", "align": "left", "sortable": False, "searchable": True},
                {"field": "description_lc", "text": "Description(Local)", "width": "30%", "align": "left", "sortable": False, "searchable": True},
            ]
    # def get_form(self, lang, url='', data=None, is_view_edit=False):
    #     if data:
    #         return get_view_form(lang, "/v1%s" % url, data, is_view_edit)

    #     return get_new_form(lang, "/v1%s" % url)


crud = CUSTOM_CRUDAPI('Gender', 'genders', TBL_GENDER, {}, schema=GenderSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Gender'])
