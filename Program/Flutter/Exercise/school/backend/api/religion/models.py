from core.model import *


class RELIGION_PARENT():
    name    = Column(String(100), nullable=False)
    name_lc = Column(String(100))


class TBL_RELIGION(RELIGION_PARENT, CoreModel):
    pass


class TBL_RELIGION_UNAUTH(RELIGION_PARENT, CoreModel):
    pass


class TBL_RELIGION_HISTORY(RELIGION_PARENT, CoreModel):
    re_version = Column(Integer, default=0, primary_key=True)


class TBL_RELIGION_DELETED(RELIGION_PARENT, CoreModel):
    pass


class TBL_RELIGION_REJECTED(RELIGION_PARENT, CoreModel):
    re_version = Column(Integer, default=0, primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
