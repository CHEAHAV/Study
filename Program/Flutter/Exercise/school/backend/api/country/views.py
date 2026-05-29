from main import app
from core.crud_api import CRUDAPI
from .models import *
from .schemas import *
from .forms import get_new_form, get_view_form



class COUNTRY_CRUDAPI(CRUDAPI):
    query_fields=['name']
    list_all = True
    def get_header(self):
        return [
            {"field": "id", "text": "ID"},
            {"field": "name", "text": "Name"},
            {"field": "name_lc", "text": "Name(Local)"},
            {"field": "note", "text": "Note"},
        ]

    def get_form(self, lang, url='', data=None, is_view_edit=False): # type: ignore
        if data:
            return get_view_form(lang, "/v1%s" % url, data, is_view_edit)

        return get_new_form(lang, "/v1%s" % url)


crud = COUNTRY_CRUDAPI('Country', 'countries', TBL_COUNTRY, {}, schema=CountrySchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Country'])


