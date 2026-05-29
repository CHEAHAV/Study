from core.model import *

class FUND_TRANSFER_PARENT():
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
    purpose_id       = Column(String(64))
    attachment       = Column(String(250))

class TBL_FUND_TRANSFER(FUND_TRANSFER_PARENT,CoreModel):
    pass

class TBL_FUND_TRANSFER_UNAUTH(FUND_TRANSFER_PARENT,CoreModel):
    pass

class TBL_FUND_TRANSFER_HISTORY(FUND_TRANSFER_PARENT,CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_FUND_TRANSFER_DELETED(FUND_TRANSFER_PARENT,CoreModel):
    pass

class TBL_FUND_TRANSFER_REJECTED(FUND_TRANSFER_PARENT,CoreModel):
    re_version    = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
