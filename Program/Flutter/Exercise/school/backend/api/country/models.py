from core.model import *


class COUNTRY_PARENT():
    id      = Column(String(64), primary_key=True, index=True)
    name    = Column(String(100), nullable=False)
    name_lc = Column(String(100), nullable=False)
    note    = Column(String(255))

class TBL_COUNTRY(COUNTRY_PARENT, CoreModel):
    pass

class TBL_COUNTRY_UNAUTH(COUNTRY_PARENT, CoreModel):
    pass

class TBL_COUNTRY_HISTORY(COUNTRY_PARENT, CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_COUNTRY_DELETED(COUNTRY_PARENT, CoreModel):
    pass

class TBL_COUNTRY_REJECTED(COUNTRY_PARENT, CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)

class TBL_COUNTRY_CODE(CoreModel): 
    id          = Column(String(64), primary_key=True, index=True)
    name        = Column(String(100), nullable=False)
    code        = Column(String(10), nullable=False)
    iso         = Column(String(10), nullable=False)
    flag_url    = Column(String(255))