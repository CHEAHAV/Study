from core.model import *

class FUND_DEPOSIT_PARENT():
    currency         = Column(String(64))
    debit_account    = Column(String(64))
    debit_coa        = Column(String(64))
    credit_account   = Column(String(64))
    credit_coa       = Column(String(64))
    transaction_date = Column(String(10))
    transaction_code = Column(String(64))
    amount           = Column(Numeric(28,9))
    lcy_amount       = Column(Numeric(28,9))
    exchange_rate    = Column(Numeric(28,16))
    reference        = Column(String(50))
    note             = Column(String(250))
    purpose          = Column(String(64))

class TBL_FUND_DEPOSIT(FUND_DEPOSIT_PARENT,CoreModel):
    pass

class TBL_FUND_DEPOSIT_UNAUTH(FUND_DEPOSIT_PARENT,CoreModel):
    pass

class TBL_FUND_DEPOSIT_HISTORY(FUND_DEPOSIT_PARENT,CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_FUND_DEPOSIT_DELETED(FUND_DEPOSIT_PARENT,CoreModel):
    pass

class TBL_FUND_DEPOSIT_REJECTED(FUND_DEPOSIT_PARENT,CoreModel):
    re_version    = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
