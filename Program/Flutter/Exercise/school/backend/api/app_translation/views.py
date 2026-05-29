from main import app
from core.crud_api import *
from .models import *
from .schemas import *
from core.lib import getLang as ___

class APP_TRANSLATION_CRUD_API(CRUDAPI):

    def get_header(self):
        return [
            {"field": "id", "text": "ID"},
            {"field": "key", "text": "Key"},
            {"field": "label", "text": "Label"},
            {"field": "lang", "text": "Language"},
        ]

crud = APP_TRANSLATION_CRUD_API('AppTranslation', 'app-translation', TBL_APP_TRANSLATION, {}, schema=AppTranslationSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['App Translation'])