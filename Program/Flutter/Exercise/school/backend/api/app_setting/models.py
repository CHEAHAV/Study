from core.model import *

class APP_SETTING_PARENT():
    id = Column(String(64), primary_key=True, index=True)
    telegram_url = Column(String(100))
    youtube_url = Column(String(200))
    facebook_url = Column(String(200))
    instagram_url = Column(String(200))
    twitter_url = Column(String(200))
    threads_url = Column(String(200))
    tiktok_url = Column(String(200))
    whatsapp_url = Column(String(200))
    linkedin_url = Column(String(200))
    support_phone_1 = Column(String(15))
    support_phone_2 = Column(String(15))
    email = Column(String(85))
    fax = Column(String(30))
    term_n_condition_url = Column(String(200), default='')
    term_n_condition = Column(Text(),default='')
    order = Column(Integer, default=0, nullable=False)
    active = Column(Boolean, default=True, nullable=False)
    app_online = Column(Boolean, default=True, nullable=False)
    otp_limit = Column(Integer, default=3)
    otp_reach_limit_duration = Column(Integer, default=30)#minute
    about_us_url = Column(String(200), default='')
    faq_url = Column(String(200), default='')
    privacy_policy_url = Column(String(200), default='')

class TBL_APP_SETTING(APP_SETTING_PARENT,CoreModel):
    pass

class TBL_APP_SETTING_UNAUTH(APP_SETTING_PARENT,CoreModel):
    pass

class TBL_APP_SETTING_HISTORY(APP_SETTING_PARENT,CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_APP_SETTING_DELETED(APP_SETTING_PARENT,CoreModel):
    pass

class TBL_APP_SETTING_REJECTED(APP_SETTING_PARENT,CoreModel):
    re_version    = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
