from core.model import *

class TRANSACTION_PARENT():
    description      = Column(String(200))
    description_lc   = Column(String(200))

class TBL_TRANSACTION(TRANSACTION_PARENT,CoreModel):
    pass

class TBL_TRANSACTION_UNAUTH(TRANSACTION_PARENT,CoreModel):
    pass

class TBL_TRANSACTION_HISTORY(TRANSACTION_PARENT,CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_TRANSACTION_DELETED(TRANSACTION_PARENT,CoreModel):
    pass

class TBL_TRANSACTION_REJECTED(TRANSACTION_PARENT,CoreModel):
    re_version    = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
