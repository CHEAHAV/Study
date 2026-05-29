from core.model import *


class APP_TRANSLATION_PARENT():
    id    = Column(String(64), primary_key=True, index=True)
    key   = Column(String(30), nullable=False)
    label = Column(String(255), nullable=False)
    lang  = Column(String(3), nullable=False)# ISO 639-1 language code

class TBL_APP_TRANSLATION(APP_TRANSLATION_PARENT, CoreModel):
    pass

class TBL_APP_TRANSLATION_UNAUTH(APP_TRANSLATION_PARENT, CoreModel):
    pass

class TBL_APP_TRANSLATION_HISTORY(APP_TRANSLATION_PARENT, CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_APP_TRANSLATION_DELETED(APP_TRANSLATION_PARENT, CoreModel):
    pass

class TBL_APP_TRANSLATION_REJECTED(APP_TRANSLATION_PARENT, CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
