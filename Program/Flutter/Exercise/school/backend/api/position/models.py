from core.model import *


class POSITION_PARENT():
    id = Column(String(64), primary_key=True)
    description = Column(String(100), nullable=False)
    description_lc = Column(String(100), nullable=False)
    workshift_ids = Column(String(255), nullable=True, default=None)


class TBL_POSITION(POSITION_PARENT, CoreModel):
    pass


class TBL_POSITION_UNAUTH(POSITION_PARENT, CoreModel):
    pass


class TBL_POSITION_HISTORY(POSITION_PARENT, CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)


class TBL_POSITION_DELETED(POSITION_PARENT, CoreModel):
    pass


class TBL_POSITION_REJECTED(POSITION_PARENT, CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
