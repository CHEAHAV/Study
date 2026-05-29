from core.model import *

class PRINCIPAL_PARENT():
    id = Column(String(64), primary_key = True, index = True)
    fullname = Column(String(100), nullable = False)
    fullname_lc = Column(String(100), nullable = False)
    address = Column(String(100))
    phone_number = Column(String(100))
    email = Column(String(100), nullable = False)
    password = Column(String(100), nullable = False)
    school_name = Column(String(100), nullable = False)
    school_address = Column(String(100), nullable = False)

class TBL_PRINCIPAL(PRINCIPAL_PARENT, CoreModel):
    pass

class TBL_PRINCIPAL_UNAUTH(PRINCIPAL_PARENT, CoreModel):
    pass

class TBL_PRINCIPAL_HISTORY(PRINCIPAL_PARENT, CoreModel):
    re_version = Column(Integer, default = '0', primary_key = True)

class TBL_PRINCIPAL_DELETED(PRINCIPAL_PARENT, CoreModel):
    pass

class TBL_PRINCIPAL_REJECTED(PRINCIPAL_PARENT, CoreModel):
    re_version = Column(Integer, default = '0', primary_key = True)
    re_deleted_at = Column(DateTime, primary_key = True)
