from core.model import *

class STUDENT_PARENT():
    id = Column(String(64), primary_key = True, index = True)
    fullname = Column(String(100), nullable = False)
    fullname_lc = Column(String(100), nullable = False)
    age = Column(Integer)
    address = Column(String(100), nullable = False)
    phone_number = Column(String(100))
    school_name = Column(String(100), nullable = False)
    school_address = Column(String(100), nullable = False)
    teacher_id = Column(String(64))

class TBL_STUDENT(STUDENT_PARENT, CoreModel):
    pass

class TBL_STUDENT_UNAUTH(STUDENT_PARENT, CoreModel):
    pass

class TBL_STUDENT_HISTORY(STUDENT_PARENT, CoreModel):
    re_version = Column(Integer, default = '0', primary_key = True)

class TBL_STUDENT_DELETED(STUDENT_PARENT, CoreModel):
    pass

class TBL_STUDENT_REJECTED(STUDENT_PARENT, CoreModel):
    re_version = Column(Integer, default = '0', primary_key = True)
    re_delete_at = Column(DateTime, primary_key = True)