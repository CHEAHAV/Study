from core.model import *
from sqlalchemy import PrimaryKeyConstraint

class CONSOLIDATED_BALANCE_PARENT():
    id                   = Column(String(64), index=True,primary_key=True)
    currency             = Column(String(3))
    balance_side         = Column(String(2))
    as_of_balance        = Column(Numeric(28,9), default=0)
    current_month        = Column(Numeric(28,9), default=0)
    current_year         = Column(Numeric(28,9), default=0)
    as_of_prev_month     = Column(Numeric(28,9), default=0)
    as_of_prev_year      = Column(Numeric(28,9), default=0)
    lcy_as_of_balance    = Column(Numeric(28,9), default=0)
    lcy_current_month    = Column(Numeric(28,9), default=0)
    lcy_current_year     = Column(Numeric(28,9), default=0)
    lcy_as_of_prev_month = Column(Numeric(28,9), default=0)
    lcy_as_of_prev_year  = Column(Numeric(28,9), default=0)
    branch_id            = Column(String(64),primary_key=True)
    
    __table_args__ = (
      PrimaryKeyConstraint('id', 'branch_id','company_id', name='pk_consolidated_balance'),
    )


class TBL_CONSOLIDATED_BALANCE(CONSOLIDATED_BALANCE_PARENT, CoreModel):
    pass

class TBL_CONSOLIDATED_BALANCE_BACKUP(CONSOLIDATED_BALANCE_PARENT, CoreModel):
    year	=	Column(Integer, index=True,primary_key=True)
    month	=	Column(Integer, index=True,primary_key=True)
    day		=	Column(Integer)
    
    __table_args__ = (
        PrimaryKeyConstraint('id', 'branch_id','company_id', 'year', 'month', name='pk_consolidated_balance_backup'),
    )


class JOURNAL_PARENT():
  id = Column(Integer, Sequence('JOURNAL_seq', start=1, increment=1),primary_key=True, index=True, autoincrement=True)
  currency         = Column(String(3))
  debit_credit     = Column(String(2))
  chart_of_account = Column(String(64))
  transaction_date = Column(Date)
  transaction_code = Column(String(64))
  operation_id     = Column(String(64)) # Funtransfer ID, Loan ID,...
  module_type      = Column(String(10)) # Loan, Funt, Joul, FunDe, ...
  reference        = Column(String(64))
  product_id       = Column(String(64))
  invoice_id       = Column(String(64))
  account_id       = Column(String(64)) # DDA, blank
  customer_id	     = Column(String(64))
  supplier_id	     = Column(String(64))
  note             = Column(String(255))
  amount           = Column(Numeric(25,9),default=0) 
  lcy_amount       = Column(Numeric(25,9),default=0)

class TBL_JOURNAL(JOURNAL_PARENT, CoreModel):
    pass

class TBL_DAILY_ACCOUNT_BALANCE(CoreModel):
  id  = Column(Integer, Sequence('DAILY_ACCOUNT_BALANCE_seq', start=1, increment=1),primary_key=True, index=True, autoincrement=True)
  account_id   = Column(String(64))
  balance_side = Column(String(2))
  system_date  = Column(Date)
  amount       = Column(Numeric(28,9), default=0)

class TBL_DAILY_COA_BALANCE(CoreModel):
  id = Column(Integer, Sequence('DAILY_COA_BALANCE_seq', start=1, increment=1),primary_key=True, index=True, autoincrement=True)
  chart_of_account = Column(String(64))
  balance_side     = Column(String(2))
  system_date      = Column(Date)
  amount           = Column(Numeric(28,9))

class TBL_ACCOUNT_ENTRY_PARENT():
  id	=	Column(Integer, primary_key=True, index=True, autoincrement=True)
  account_id		    =	Column(String(64))
  customer_id	      =	Column(String(64))
  supplier_id	      = Column(String(64))
  chart_of_account	=	Column(String(64))
  currency		      =	Column(String(3))
  debit_credit		  =	Column(String(2))
  amount			      =	Column(Numeric(28,9), default=0)
  note			        =	Column(String(255))
  transaction_code	=	Column(String(64))
  transaction_date	=	Column(Date)
  operation_id		  =	Column(String(64))
  reference		      =	Column(String(64))
  product_id        = Column(String(64))
  invoice_id        = Column(String(64))
  module_type		    =	Column(String(10))

class TBL_ACCOUNT_ENTRY(TBL_ACCOUNT_ENTRY_PARENT,CoreModel):
  pass
