from core.model import *

class MULTI_JOURNAL_PARENT():
    currency_id		    =	Column(String(3))
    transaction_date	=	Column(String(10))
    exchange_rate	    =	Column(Numeric(28,9),default=0)
    total_dr_amount 	= 	Column(Numeric(28,9),default=0)
    total_cr_amount 	= 	Column(Numeric(28,9),default=0)
    note 			    =	Column(String(255))
    attachment		    =	Column(String(200))

class TBL_MULTI_JOURNAL(MULTI_JOURNAL_PARENT,CoreModel):
    pass

class TBL_MULTI_JOURNAL_UNAUTH(MULTI_JOURNAL_PARENT,CoreModel):
    pass

class TBL_MULTI_JOURNAL_HISTORY(MULTI_JOURNAL_PARENT,CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_MULTI_JOURNAL_DELETED(MULTI_JOURNAL_PARENT,CoreModel):
    pass

class TBL_MULTI_JOURNAL_REJECTED(MULTI_JOURNAL_PARENT,CoreModel):
    re_version    = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(String(30), default='', primary_key=True)

class MULTI_JOURNAL_DETAIL_PARENT():
    parent_id 			=	Column(String(64))
    debit_credit		=	Column(String(2))
    chart_of_account_id =	Column(String(64))
    account		        =	Column(String(64))
    amount		        =	Column(Numeric(28,9),default=0)
    transaction_code	=	Column(String(64))
    reference 		    =	Column(String(50))
    note 			    =	Column(String(255))

class TBL_MULTI_JOURNAL_DETAIL(MULTI_JOURNAL_DETAIL_PARENT,CoreModel):
    pass

class TBL_MULTI_JOURNAL_DETAIL_UNAUTH(MULTI_JOURNAL_DETAIL_PARENT,CoreModel):
    pass

class TBL_MULTI_JOURNAL_DETAIL_HISTORY(MULTI_JOURNAL_DETAIL_PARENT,CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_MULTI_JOURNAL_DETAIL_DELETED(MULTI_JOURNAL_DETAIL_PARENT,CoreModel):
    pass

class TBL_MULTI_JOURNAL_DETAIL_REJECTED(MULTI_JOURNAL_DETAIL_PARENT,CoreModel):
    re_version    = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)

