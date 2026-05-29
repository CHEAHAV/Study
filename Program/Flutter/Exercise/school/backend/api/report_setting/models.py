from core.model import *

class REPORT_SETTING_PARENT():
    id               = Column(String(64), primary_key=True, index=True)
    income_statement = Column(String(64))
    balance_sheet    = Column(String(64))

class TBL_REPORT_SETTING(REPORT_SETTING_PARENT, CoreModel):
    pass

class TBL_REPORT_SETTING_UNAUTH(REPORT_SETTING_PARENT, CoreModel):
    pass

class TBL_REPORT_SETTING_HISTORY(REPORT_SETTING_PARENT, CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_REPORT_SETTING_DELETED(REPORT_SETTING_PARENT, CoreModel):
    pass

class TBL_REPORT_SETTING_REJECTED(REPORT_SETTING_PARENT, CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
