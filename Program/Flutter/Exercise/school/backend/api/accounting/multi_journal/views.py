from decimal import Decimal
from api.accounting.account.models import TBL_ACCOUNT
from api.accounting.account_product.models import TBL_ACCOUNT_PRODUCT
from api.accounting.chart_of_account.models import TBL_CHART_OF_ACCOUNT
from api.accounting.transaction.models import TBL_TRANSACTION
from api.currency.models import TBL_CURRENCY
from api.user.models import TBL_USER_CASH_ACCOUNT
from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *
import lib.accounting_tool as at
import lib.acc_validation as av
import lib.helper as helper
import lib.datalib as dl
import lib.currency_lib as cl

class CUSTOM_CRUDAPI(CRUDAPI):
  
  def get_header(self):
    return [
        {"field": "id", "text": "ID"},
        {"field":"currency_id"},
        {"field": "description", "model": TBL_CURRENCY, "label": "currency_name"},
        {"field":"transaction_date"},
        {"field":"exchange_rate"},
        {"field":"total_dr_amount"},
        {"field":"total_cr_amount"},
        {"field":"note"},
        {"field":"attachment"}
    ]
    
  def get_list_query(self, model):
    return db.query(model).outerjoin(TBL_CURRENCY, TBL_CURRENCY.id == model.currency_id)
  
  def get_header_sub(self):
    return {
      'debit_credit': [
        {"field": "id"},
        {"field": "debit_credit"},
        {"field": "chart_of_account_id"},
        {"field": "", "concat": [{"field": "chart_of_account_id"},{"field": "account_title", "model": TBL_CHART_OF_ACCOUNT}], "label": "chart_of_account_name"},
        {"field": "amount"},
        {"field": "transaction_code"},
        {"field": "description", "model": TBL_TRANSACTION, "label": "transaction_name"},
        {"field": "reference"},
        {"field": "note"}
      ]
    }
    
  def get_vsi_query(self, record_type=''):
    model = getattr(self.moduleList, str(self.sub_models.get('debit_credit').__name__) + record_type)
    obj   = db.query(model).\
            outerjoin(TBL_TRANSACTION, TBL_TRANSACTION.id == model.transaction_code).\
            outerjoin(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id == model.chart_of_account_id)
              
    return { 'debit_credit': obj }
  
  def check_validation(self, je_data, dr_cr_data=[]):
    AV 			 = av.ACC_VALIDATION()
    Errors   = {}
    error    = {}
    
    currency = je_data.get('currency_id','')
    transaction_date = je_data.get('transaction_date','')
    dr_error = {}
    total_dr_amount = 0
    total_cr_amount = 0
    
    count = 0
    for d in dr_cr_data:
      coa	    =	d.get('chart_of_account_id','')
      dr_cr   = d.get('debit_credit','')
      amount  = d.get('amount',0)
      ap_obj 	= db.query(TBL_ACCOUNT_PRODUCT).\
                filter(TBL_ACCOUNT_PRODUCT.chart_of_account==coa).\
                first()
      total_dr_amount += amount
      
      if ap_obj:
        a_obj = db.query(TBL_USER_CASH_ACCOUNT.id, TBL_USER_CASH_ACCOUNT.account_id).\
                join(TBL_ACCOUNT, TBL_ACCOUNT.id==TBL_USER_CASH_ACCOUNT.account_id).\
                filter(TBL_ACCOUNT.chart_of_account == coa).\
                filter(TBL_USER_CASH_ACCOUNT.parent_id == self.current_user.id).\
                first()
        if not a_obj:
          error.update({"%s"%(count): { 'chart_of_account_id' :  'This COA required Account'}})
      
      coa_obj =	db.query(TBL_CHART_OF_ACCOUNT).filter(TBL_CHART_OF_ACCOUNT.id==coa,TBL_CHART_OF_ACCOUNT.currency==currency).first()
      if not coa_obj:
        error.update({"%s"%(count): { 'chart_of_account_id' : 'Currency and chart of account is not match.'}})
        
      CheckAccount = AV.validateCOABalance(coa, dr_cr, amount, Branch=self.current_user.working_branch)
      if not CheckAccount[0]:
        error.update({"%s"%(count): { 'chart_of_account_id' : CheckAccount[1] }})
        
      if amount <= 0:
        error.update({"%s"%(count): { 'amount' : 'Amount must be greater than 0' }})
        
      t_obj = db.query(TBL_TRANSACTION).filter(TBL_TRANSACTION.id==d['transaction_code']).first()
      if not t_obj:
        error.update({"%s"%(count): { 'transaction_code' : 'Transaction code not found' }})
        
      count += 1
    
    CheckAccount 	=	AV.checkTransactionDate(transaction_date, Branch=self.current_user.working_branch)
    if not CheckAccount[0]:
      Errors['transaction_date'] = CheckAccount[1]
    
    if error:
      Errors['debit_credit'] = error
     
    if Errors:
      return False, Errors
    
    return True,''
 
  def before_save(self):
    dr_cr_data = self.sub_item.get('debit_credit', [])
    exchange_rate = helper.getRevaluationRate(self.item.get('currency_id',''), db=db)
    
    total_dr_amount = 0
    total_cr_amount = 0
    
    for d in dr_cr_data:
      if d.get('debit_credit') == 'Dr':
        total_dr_amount += Decimal(d.get('amount', 0))
      else:
        total_cr_amount += Decimal(d.get('amount', 0))
    
    # print(total_cr_amount, total_dr_amount, '==================')
    self.item.update({
      'total_dr_amount': total_dr_amount,
      'total_cr_amount': total_cr_amount,
      'exchange_rate': exchange_rate
    })
      
    if cl.formatNumberRound(total_dr_amount) != cl.formatNumberRound(total_cr_amount):
      return False, {'total_dr_amount': core_lib.getLang('amount_not_match', {}, lang=self.lang)}
        
          
    cv = self.check_validation(self.item, dr_cr_data=dr_cr_data)
    if not cv[0]:
      return cv
    
    if not self.get_num_of_auth():
      self.postJournal(self.item, dr_cr_data, exchange_rate=exchange_rate)
   
    return True,''
  
  def after_approve(self):
    obj   = db.query(TBL_MULTI_JOURNAL).filter(TBL_MULTI_JOURNAL.id==self.id).first()
    data  = jsonable_encoder(obj)
    
    dr_cr_obj = db.query(TBL_MULTI_JOURNAL_DETAIL).\
      filter(TBL_MULTI_JOURNAL_DETAIL.parent_id==self.id).\
      all()
    dr_cr_data = jsonable_encoder(dr_cr_obj)
      
    cv    = self.check_validation(data, dr_cr_data=dr_cr_data)
    if not cv[0]:
      return cv
    self.postJournal(data, dr_cr_data, exchange_rate=obj.exchange_rate)
    
    return True,''

  def before_update(self):
    obj = db.query(TBL_MULTI_JOURNAL).filter(TBL_MULTI_JOURNAL.id==self.id).first()
    if obj and obj.re_status == 'AUTH':
      return False, {'id': core_lib.getLang('record_cannot_change', {}, lang=self.lang)}
  
  def before_delete(self):
    obj = db.query(TBL_MULTI_JOURNAL).filter(TBL_MULTI_JOURNAL.id==self.id).first()
    if obj and obj.re_status == 'AUTH':
      return False, {'id': core_lib.getLang('record_cannot_change', {}, lang=self.lang)}

  def postJournal(self, j_obj, data, exchange_rate=1):
    try:
      for d in data:
        account = ''
        coa	    =	d.get('chart_of_account_id','')
        ap_obj 	= db.query(TBL_ACCOUNT_PRODUCT).\
                    filter(TBL_ACCOUNT_PRODUCT.chart_of_account==coa).\
                    first()
        if ap_obj:
          a_obj = db.query(TBL_USER_CASH_ACCOUNT.id, TBL_USER_CASH_ACCOUNT.account_id).\
            join(TBL_ACCOUNT, TBL_ACCOUNT.id==TBL_USER_CASH_ACCOUNT.account_id).\
            filter(TBL_ACCOUNT.chart_of_account == coa).\
            filter(TBL_USER_CASH_ACCOUNT.parent_id == self.current_user.id).\
            first()
          if a_obj:
            account = a_obj.account_id
          
        dt = {
          'currency': j_obj['currency_id'],
          'debit_credit': d['debit_credit'],
          'chart_of_account': d['chart_of_account_id'],
          'transaction_date': j_obj['transaction_date'],
          'transaction_code': d['transaction_code'],
          'operation_id': self.id,
          'module_type': 'MJ',
          'reference': d['reference'],
          'account_id': account,
          'note': d['note'],
          'amount': d['amount'],
          'exchange_rate': exchange_rate,
          'branch_id': self.current_user.working_branch,
          're_created_by': self.current_user.id,
          're_created_at': datetime.now()
        }
        
        at.ACCOUNTING_TOOL(db, **dt).postAccounting()
    
    except Exception as e:
      raise e
    
crud = CUSTOM_CRUDAPI('MultiJournal','multi-journal', TBL_MULTI_JOURNAL,{
  'debit_credit':TBL_MULTI_JOURNAL_DETAIL
}, schema=MultiJournalSchema, sub_schema=MultiJournalListSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Multi Journal'])
