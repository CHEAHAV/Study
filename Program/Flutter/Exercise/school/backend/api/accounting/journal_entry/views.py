from decimal import Decimal
from api.accounting.account.models import TBL_ACCOUNT
from api.accounting.account_product.models import TBL_ACCOUNT_PRODUCT
from api.accounting.chart_of_account.models import TBL_CHART_OF_ACCOUNT
from api.user.models import TBL_USER_CASH_ACCOUNT
from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *
from api.accounting.acc_setting.models import TBL_ACC_SETTING
import lib.accounting_tool as at
from lib.helper import getRevaluationRate
import lib.datalib as dl
import lib.acc_validation as av

class CUSTOM_CRUDAPI(CRUDAPI):
  
  def get_header(self):
    return [
        {"field": "id", "text": "ID"},
        {"field":"currency"},
        {"field":"debit_account"},
        {"field":"debit_coa"},
        {"field":"credit_account"},
        {"field":"credit_coa"},
        {"field":"transaction_date"},
        {"field":"transaction_code"},
        {"field":"amount"},
        {"field":"lcy_amount"},
        {"field":"exchange_rate"},
        {"field":"reference"},
        {"field":"note"},
        {"field":"purpose"}
    ]
  
  def check_validation(self, Dict={},lang=''):
    AV 				= av.ACC_VALIDATION()
    Account		=	Dict.get('debit_account','')
    DebitCOA	=	Dict.get('debit_coa','')
    Amount 		=	Dict.get('amount',0)
    APObj 		= db.query(TBL_ACCOUNT_PRODUCT).\
                filter(TBL_ACCOUNT_PRODUCT.chart_of_account==DebitCOA).\
                first()

    Errors    = {}
    Currency 	=	Dict.get('currency','')
    ObjCOA 		=	db.query(TBL_CHART_OF_ACCOUNT).filter(TBL_CHART_OF_ACCOUNT.id==DebitCOA,TBL_CHART_OF_ACCOUNT.currency==Currency).first()
    
    if not ObjCOA:
      Errors['debit_coa'] = 'Currency and chart of account is not match.'
    
    if APObj and Account == '':
        Errors['debit_coa'] = 'This COA required Account'

    CheckAccount = AV.validateCOABalance(DebitCOA, 'Dr', Amount, Branch=self.current_user.working_branch)
    if not CheckAccount[0]:
      Errors['debit_coa'] = CheckAccount[1]
      
    # validate credit coa
    CrAccount =	Dict.get('credit_account','')
    CreditCOA =	Dict.get('credit_coa','')
    APObj 		= db.query(TBL_ACCOUNT_PRODUCT).\
                filter(TBL_ACCOUNT_PRODUCT.chart_of_account==CreditCOA).\
                first()

    ObjCOA 		=	db.query(TBL_CHART_OF_ACCOUNT).filter(TBL_CHART_OF_ACCOUNT.id==CreditCOA,TBL_CHART_OF_ACCOUNT.currency==Currency).first()
    if not ObjCOA:
      Errors['credit_coa'] = 'Currency and chart of account is not match.'
    
    if APObj and CrAccount == '':
      Errors['credit_coa'] = 'This COA required Account'
    
    CheckAccount = AV.validateCOABalance(CreditCOA, 'Cr', Amount, Branch=self.current_user.working_branch)
    if not CheckAccount[0]:
      Errors['credit_coa'] = CheckAccount[1]
      
    TransactionDate	=	Dict.get('transaction_date','')
    CheckAccount 	=	AV.checkTransactionDate(TransactionDate, Branch=self.current_user.working_branch)
    if not CheckAccount[0]:
      Errors['transaction_date'] = CheckAccount[1]
      
    if Errors:
      return_data = dict(
            status=False,
            title=core_lib.getLang('notice', {}, lang=lang),
            message=core_lib.getLang('try_again_in_title', {}, lang=lang),
            error=Errors,
          )
      return False, render_detail(**return_data)
    
    return True,''
 
  def before_save(self):
    debit_coa	=	self.item.get('debit_coa','')
    ap_d_obj 		= db.query(TBL_ACCOUNT_PRODUCT).\
                filter(TBL_ACCOUNT_PRODUCT.chart_of_account==debit_coa).\
                first()
    if ap_d_obj:
      a_obj = db.query(TBL_USER_CASH_ACCOUNT.id, TBL_USER_CASH_ACCOUNT.account_id).\
        join(TBL_ACCOUNT, TBL_ACCOUNT.id==TBL_USER_CASH_ACCOUNT.account_id).\
        filter(TBL_ACCOUNT.chart_of_account == debit_coa).\
        filter(TBL_USER_CASH_ACCOUNT.parent_id == self.current_user.id).\
        first()
      if not a_obj:
        self.item.update({'debit_account': a_obj.account_id})
        
    credit_coa	=	self.item.get('credit_coa','')
    ap_c_obj 		= db.query(TBL_ACCOUNT_PRODUCT).\
                filter(TBL_ACCOUNT_PRODUCT.chart_of_account==credit_coa).\
                first()
    if ap_c_obj:
      a_obj = db.query(TBL_USER_CASH_ACCOUNT.id, TBL_USER_CASH_ACCOUNT.account_id).\
        join(TBL_ACCOUNT, TBL_ACCOUNT.id==TBL_USER_CASH_ACCOUNT.account_id).\
        filter(TBL_ACCOUNT.chart_of_account == credit_coa).\
        filter(TBL_USER_CASH_ACCOUNT.parent_id == self.current_user.id).\
        first()
      if not a_obj:
        self.item.update({'credit_account': a_obj.account_id})
        
          
    cv = self.check_validation(self.item, self.lang)
    if not cv[0]:
      return cv
    
    exchange_rate = getRevaluationRate(self.item['currency'], db=db)
    self.item.update({
      'module_type': 'JE',
      'lcy_amount': Decimal(self.item['amount'])/exchange_rate,
      'exchange_rate': exchange_rate,
    })
    if not self.get_num_of_auth():
      auth_data = [{
          'id': self.current_user.id,
          'status': 'APPROVED',
          'datetime': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }]
      Dict = self.item
      Dict.update({'branch_id': self.current_user.working_branch})
      Dict.update({'re_created_by': self.current_user.id})
      Dict.update({'re_created_at': datetime.now()})
      Dict.update({'authorization': auth_data})
      
      aObj	=	at.ACCOUNTING_TOOL(db, **Dict)
      aObj.postDoubleEntry()

    return True,''
  
  def after_save(self):

    return True,''
  
  def after_approve(self):
    obj = db.query(TBL_JOURNAL_ENTRY).filter(TBL_JOURNAL_ENTRY.id==self.id).first()
    data = dl.convertObjToDict(obj)
    cv = self.check_validation(data, self.lang)
    if not cv[0]:
      return cv
    
    aObj	=	at.ACCOUNTING_TOOL(db, **data)
    aObj.postDoubleEntry()
    return True,''

  def before_update(self):
    obj = db.query(TBL_JOURNAL_ENTRY).filter(TBL_JOURNAL_ENTRY.id==self.id).first()
    if obj and obj.re_status == 'AUTH':
      return_data = dict(
            status=False,
            title=core_lib.getLang('notice', {}, lang=self.lang),
            module='Currency Exchange',
            message=core_lib.getLang('try_again_in_title', {}, lang=self.lang),
            error={'currency': core_lib.getLang('record_cannot_change', {}, lang=self.lang)},
          )
      return False, render_detail(**return_data)
  
  def before_delete(self):
    obj = db.query(TBL_JOURNAL_ENTRY).filter(TBL_JOURNAL_ENTRY.id==self.id).first()
    if obj and obj.re_status == 'AUTH':
      return_data = dict(
            status=False,
            title=core_lib.getLang('notice', {}, lang=self.lang),
            module='Currency Exchange',
            message=core_lib.getLang('try_again_in_title', {}, lang=self.lang),
            error={'currency': core_lib.getLang('record_cannot_change', {}, lang=self.lang)},
          )
      return False, render_detail(**return_data)


crud = CUSTOM_CRUDAPI('JournalEntry','journal-entry', TBL_JOURNAL_ENTRY,{},schema=JournalEntrySchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Journal Entry'])
