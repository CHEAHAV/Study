from core.model import *

class BATCH_JOB_PARENT():
    id            = Column(String(64), primary_key=True)
    tool_name     = Column(String(64))
    description   = Column(String(64))
    enable        = Column(Boolean, default=False)
    order         = Column(Integer)

class TBL_BATCH_JOB(BATCH_JOB_PARENT, CoreModel):
    pass

class TBL_BATCH_JOB_UNAUTH(BATCH_JOB_PARENT, CoreModel):
    pass

class TBL_BATCH_JOB_HISTORY(BATCH_JOB_PARENT, CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_BATCH_JOB_DELETED(BATCH_JOB_PARENT, CoreModel):
    pass

class TBL_BATCH_JOB_REJECTED(BATCH_JOB_PARENT, CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
