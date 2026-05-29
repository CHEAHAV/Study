from core.model import *

class TEACHER_PARENT():
    id = Column(String(64), primary_key = True, index = True)
    fullname = Column(String(100), nullable = False)
    fullname_lc = Column(String(100), nullable = False)
    age = Column(Integer)
    phone_number = Column(String(100))
    email = Column(String(100), nullable = False)
    password = Column(String(100), nullable = False)
    address = Column(String(100), nullable = False)
    school_name = Column(String(100), nullable = False)
    school_address = Column(String(100), nullable = False)
    principal_id = Column(String(64))

class TBL_TEACHER(TEACHER_PARENT, CoreModel):
    pass

class TBL_TEACHER_UNAUTH(TEACHER_PARENT, CoreModel):
    pass

class TBL_TEACHER_HISTORY(TEACHER_PARENT, CoreModel):
    re_version = Column(Integer, default = '0', primary_key = True)

class TBL_TEACHER_DELETED(TEACHER_PARENT, CoreModel):
    pass

class TBL_TEACHER_REJECTED(TEACHER_PARENT, CoreModel):
    re_version = Column(Integer, default = '0', primary_key = True)
    re_deleted_at = Column(DateTime, primary_key = True)