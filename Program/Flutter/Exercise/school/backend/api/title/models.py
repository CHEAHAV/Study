from core.model import *

class TITLE_PARENT():
    id = Column(String(64), primary_key=True)
    description = Column(String(10), nullable=False)
    description_lc = Column(String(10), nullable=False)

class TBL_TITLE(TITLE_PARENT, CoreModel):
    pass

class TBL_TITLE_UNAUTH(TITLE_PARENT, CoreModel):
    pass

class TBL_TITLE_HISTORY(TITLE_PARENT, CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_TITLE_DELETED(TITLE_PARENT, CoreModel):
    pass

class TBL_TITLE_REJECTED(TITLE_PARENT, CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
