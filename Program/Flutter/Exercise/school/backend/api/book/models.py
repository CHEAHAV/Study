from core.model import *

class BOOK_PARENT():
    id = Column(String(64), primary_key = True, index = True)
    name = Column(String(100), nullable = False)
    name_lc = Column(String(100), nullable = False)
    student_id = Column(String(54))

class TBL_BOOK(BOOK_PARENT, CoreModel):
    pass

class TBL_BOOK_UNAUTH(BOOK_PARENT, CoreModel):
    pass

class TBL_BOOK_HISTORY(BOOK_PARENT, CoreModel):
    re_version = Column(Integer, default = '0', primary_key = True)

class TBL_BOOK_DELETED(BOOK_PARENT, CoreModel):
    pass

class TBL_BOOK_REJECTED(BOOK_PARENT, CoreModel):
    re_version = Column(Integer, default = '0', primary_key = True)
    re_deleted_at = Column(DateTime, primary_key = True)