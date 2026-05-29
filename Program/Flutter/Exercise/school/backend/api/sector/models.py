from core.model import *

class SECTOR_PARENT():
    id = Column(String(64), primary_key=True, index=True)
    description = Column(String(150), nullable=False)
    description_lc = Column(String(150))
    main = Column(String(64))

class TBL_SECTOR(SECTOR_PARENT, CoreModel):
    pass

class TBL_SECTOR_UNAUTH(SECTOR_PARENT, CoreModel):
    pass

class TBL_SECTOR_HISTORY(SECTOR_PARENT, CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_SECTOR_DELETED(SECTOR_PARENT, CoreModel):
    pass

class TBL_SECTOR_REJECTED(SECTOR_PARENT, CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
