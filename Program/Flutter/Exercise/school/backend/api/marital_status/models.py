from core.model import *

class MARITAL_STATUS_PARENT():
    id = Column(String(64), primary_key=True)
    description = Column(String(30), nullable=False)
    description_lc = Column(String(30), nullable=False)

class TBL_MARITAL_STATUS(MARITAL_STATUS_PARENT, CoreModel):
    pass

class TBL_MARITAL_STATUS_UNAUTH(MARITAL_STATUS_PARENT, CoreModel):
    pass

class TBL_MARITAL_STATUS_HISTORY(MARITAL_STATUS_PARENT, CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_MARITAL_STATUS_DELETED(MARITAL_STATUS_PARENT, CoreModel):
    pass

class TBL_MARITAL_STATUS_REJECTED(MARITAL_STATUS_PARENT, CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
