from core.model import *

class RELATIONSHIP_PARENT():
    id                 = Column(String(64), primary_key=True)
    description        = Column(String(30), nullable=False)
    description_lc     = Column(String(30))

class TBL_RELATIONSHIP(RELATIONSHIP_PARENT,CoreModel):
    pass

class TBL_RELATIONSHIP_UNAUTH(RELATIONSHIP_PARENT,CoreModel):
    pass

class TBL_RELATIONSHIP_HISTORY(RELATIONSHIP_PARENT,CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_RELATIONSHIP_DELETED(RELATIONSHIP_PARENT,CoreModel):
    pass

class TBL_RELATIONSHIP_REJECTED(RELATIONSHIP_PARENT,CoreModel):
    re_version    = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(String(30), default='', primary_key=True)
