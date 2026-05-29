from core.model import *

class PROVISION_PARENT():
    name                = Column(String(50))
    overdue_from        = Column(Integer, default=0)
    overdue_to          = Column(Integer, default=0)
    rate                = Column(Numeric(28,9))
    chart_of_account_id = Column(String(64))

class TBL_PROVISION(PROVISION_PARENT,CoreModel):
    pass

class TBL_PROVISION_UNAUTH(PROVISION_PARENT,CoreModel):
    pass

class TBL_PROVISION_HISTORY(PROVISION_PARENT,CoreModel):
    re_version = Column(Integer, default=0, primary_key=True)

class TBL_PROVISION_DELETED(PROVISION_PARENT,CoreModel):
    pass

class TBL_PROVISION_REJECTED(PROVISION_PARENT,CoreModel):
    re_version    = Column(Integer, default=0, primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
