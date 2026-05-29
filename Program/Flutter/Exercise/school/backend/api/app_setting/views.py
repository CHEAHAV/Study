from main import app
from core.crud_api import *
from .models import *
from .schemas import *
from fastapi.responses import HTMLResponse
from core.lib import getLang as ___


class CUSTOM_CRUDAPI(CRUDAPI):
  query_fields = ['description']
        
  def get_header(self):
    return [
        {"field": "id", "text": "ID"},
        {"field":"telegram_url"},
        {"field":"youtube_url"},
        {"field":"facebook_url"},
        {"field":"instagram_url"},
        {"field":"twitter_url"},
        {"field":"threads_url"},
        {"field":"tiktok_url"},
        {"field":"whatsapp_url"},
        {"field":"linkedin_url"},
        {"field":"support_phone_1"},
        {"field":"support_phone_2"},
        {"field":"email"},
        {"field":"fax"},
        {"field":"term_n_condition_url"},
        {"field":"term_n_condition"},
        {"field":"order"},
        {"field":"active"},
        {"field":"app_online"},
        {"field":"otp_limit"},
        {"field":"otp_reach_limit_duration"},
        {"field":"about_us_url"},
        {"field":"faq_url"},
        {"field":"privacy_policy_url"}
    ]
  
  def before_save(self):
    # Check if the app setting already exists
    obj = db.query(self.model).first()
    
    if obj:
      return False, {'id': 'App setting already exists'}
    
    return True, ''

crud = CUSTOM_CRUDAPI('AppSetting', 'app-setting', TBL_APP_SETTING, {}, schema=AppSettingSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['App Setting'])
