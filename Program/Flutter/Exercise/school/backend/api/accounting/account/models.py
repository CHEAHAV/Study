from core.model import *

class ACCOUNT_PARENT():
    customer_id         = Column(String(64))
    account_name        = Column(String(100))
    bank_name           = Column(String(100))
    chart_of_account    = Column(String(20))
    balance_side        = Column(String(2))
    currency            = Column(String(3))
    join_account        = Column(String(3)) # Yes or No
    interest_rate       = Column(String(11))
    fixed_rate          = Column(String(3))
    charge              = Column(Numeric(20, 2),default=0)
    open_date           = Column(String(15))
    accrue_interest     = Column(Numeric(28, 9),default=0)
    accrue_cur_month    = Column(Numeric(28, 9),default=0)
    accrue_int_book     = Column(Numeric(28, 9),default=0)
    accrue_cur_capital  = Column(Numeric(28, 9),default=0)
    next_accrue_date    = Column(String(20))
    product             = Column(String(64))
    balance             = Column(Numeric(25, 9),default=0)
    available_bal       = Column(Numeric(25, 9),default=0)
    blocked_bal         = Column(Numeric(25, 9),default=0)
    account_status      = Column(String(5)) # Close or Open
    closing_date        = Column(String(15))
    block               = Column(Boolean)
    block_reason        = Column(String(255))
    last_tran_date      = Column(String(15))
    dormant             = Column(String(3))
    officer_id          = Column(String(64))
    tax                 = Column(String(64))
    maturity_date       = Column(String(10))
    limited_amount      = Column(Numeric(28, 9),default=0)
    type                = Column(String(20))
    allow_negative      = Column(String(2)) #Y=allow posting to make balance under zero, N=not allow
    allowed_trans       = Column(String(3),default='A')#A=All, W=Withdrawal, D=Deposit, N=Not Allow

class TBL_ACCOUNT(ACCOUNT_PARENT,CoreModel):
    pass

class TBL_ACCOUNT_UNAUTH(ACCOUNT_PARENT,CoreModel):
    pass

class TBL_ACCOUNT_HISTORY(ACCOUNT_PARENT,CoreModel):
    re_version = Column(Integer, default=0, primary_key=True)

class TBL_ACCOUNT_DELETED(ACCOUNT_PARENT,CoreModel):
    pass

class TBL_ACCOUNT_REJECTED(ACCOUNT_PARENT,CoreModel):
    re_version    = Column(Integer, default=0, primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
