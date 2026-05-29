from core.model import *

class CHART_OF_ACCOUNT_PARENT():
    account_title 			= Column(String(200))
    account_type 			= Column(String(2))#C=Cash, I=Income, E=Expense, P=Payable, R=Receivable, S=Suspense, L=Clearing, N=Normal
    account_classification	= Column(String(2))#('A','Assets'),('L','Liability'),('C','Capital Equity'), ('I','Income'),('E','Expense'),('O','Off Balance Sheet')],
    main_account			= Column(String(64))
    currency 				= Column(String(3))
    posting_side 			= Column(String(10))
    balance_side 			= Column(String(10))
    allow_negative_balance	= Column(String(3))
    allow_posting			= Column(String(3))
    allow_direct_posting 	= Column(String(3))
    active 					= Column(String(3))
    description				= Column(Text())

class TBL_CHART_OF_ACCOUNT(CHART_OF_ACCOUNT_PARENT,CoreModel):
    pass

class TBL_CHART_OF_ACCOUNT_UNAUTH(CHART_OF_ACCOUNT_PARENT,CoreModel):
    pass

class TBL_CHART_OF_ACCOUNT_HISTORY(CHART_OF_ACCOUNT_PARENT,CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_CHART_OF_ACCOUNT_DELETED(CHART_OF_ACCOUNT_PARENT,CoreModel):
    pass

class TBL_CHART_OF_ACCOUNT_REJECTED(CHART_OF_ACCOUNT_PARENT,CoreModel):
    re_version    = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)
