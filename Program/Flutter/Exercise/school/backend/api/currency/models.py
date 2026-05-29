from core.model import *


class CURRENCY_PARENT():
    id = Column(String(64), primary_key=True, index=True)
    description      = Column(String(50))
    buy_rate         = Column(Numeric(41, 16))
    sell_rate        = Column(Numeric(41, 16))
    mid_rate         = Column(Numeric(41, 16))
    reporting_rate   = Column(Numeric(41, 16))
    gdt_rate         = Column(Numeric(41, 16))
    minimum_unit     = Column(String(10))
    decimal_place    = Column(String(2))
    currency_sign    = Column(String(10))
    revaluation_rate = Column(Numeric(41, 16))
    other_rate       = Column(Numeric(41, 16))
    system_date      = Column(String(10))

class TBL_CURRENCY(CURRENCY_PARENT, CoreModel):
    pass

class TBL_CURRENCY_UNAUTH(CURRENCY_PARENT, CoreModel):
    pass

class TBL_CURRENCY_HISTORY(CURRENCY_PARENT, CoreModel):
    re_version = Column(Integer, default=0, primary_key=True)

class TBL_CURRENCY_DELETED(CURRENCY_PARENT, CoreModel):
    pass

class TBL_CURRENCY_REJECTED(CURRENCY_PARENT, CoreModel):
    re_version = Column(Integer, default=0, primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
