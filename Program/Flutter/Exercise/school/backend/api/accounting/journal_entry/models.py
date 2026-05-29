from core.model import *

class JOURNAL_ENTRY_PARENT():
    currency         = Column(String(3))
    debit_account    = Column(String(20))
    debit_coa        = Column(String(20))
    credit_account   = Column(String(20))
    credit_coa       = Column(String(20))
    transaction_date = Column(String(10))
    transaction_code = Column(String(5))
    amount           = Column(Numeric(28,9))
    lcy_amount       = Column(Numeric(28,9))
    exchange_rate    = Column(Numeric(28,16))
    reference        = Column(String(50))
    note             = Column(String(255))
    purpose          = Column(String(64))

class TBL_JOURNAL_ENTRY(JOURNAL_ENTRY_PARENT,CoreModel):
    pass

class TBL_JOURNAL_ENTRY_UNAUTH(JOURNAL_ENTRY_PARENT,CoreModel):
    pass

class TBL_JOURNAL_ENTRY_HISTORY(JOURNAL_ENTRY_PARENT,CoreModel):
    re_version = Column(Integer, default=0, primary_key=True)

class TBL_JOURNAL_ENTRY_DELETED(JOURNAL_ENTRY_PARENT,CoreModel):
    pass

class TBL_JOURNAL_ENTRY_REJECTED(JOURNAL_ENTRY_PARENT,CoreModel):
    re_version    = Column(Integer, default=0, primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
