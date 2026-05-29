from core.model import *

class SETTING_PARENT():
    id          = Column(String(64), primary_key=True)
    value       = Column(Text, nullable=False)
    note        = Column(String(200), nullable=False)

class TBL_SETTING(SETTING_PARENT,CoreModel):
    pass

class TBL_SETTING_UNAUTH(SETTING_PARENT,CoreModel):
    pass

class TBL_SETTING_HISTORY(SETTING_PARENT,CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_SETTING_DELETED(SETTING_PARENT,CoreModel):
    pass

class TBL_SETTING_REJECTED(SETTING_PARENT,CoreModel):
    re_version    = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(String(30), default='', primary_key=True)
