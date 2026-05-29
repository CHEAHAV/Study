from core.model import *


class NATIONALITY_PARENT():
    id = Column(String(64), primary_key=True, index=True)
    description = Column(String(25), nullable=False)
    description_lc = Column(String(25), nullable=False)

class TBL_NATIONALITY(NATIONALITY_PARENT, CoreModel):
    pass

class TBL_NATIONALITY_UNAUTH(NATIONALITY_PARENT, CoreModel):
    pass

class TBL_NATIONALITY_HISTORY(NATIONALITY_PARENT, CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_NATIONALITY_DELETED(NATIONALITY_PARENT, CoreModel):
    pass

class TBL_NATIONALITY_REJECTED(NATIONALITY_PARENT, CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
