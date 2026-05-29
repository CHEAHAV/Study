from decimal import Decimal
from api.accounting.account.models import TBL_ACCOUNT
from api.accounting.account_product.models import TBL_ACCOUNT_PRODUCT
from api.accounting.chart_of_account.models import TBL_CHART_OF_ACCOUNT
from api.accounting.transaction.models import TBL_TRANSACTION
from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *
from api.accounting.acc_setting.models import TBL_ACC_SETTING
import lib.accounting_tool as at
from lib.helper import getRevaluationRate
import lib.datalib as dl
import lib.acc_validation as av
from sqlalchemy.orm import aliased
from api.purpose.models import TBL_PURPOSE

class CUSTOM_CRUDAPI(CRUDAPI):
  C1 = aliased(TBL_CHART_OF_ACCOUNT)
  A1 = aliased(TBL_ACCOUNT)
  
  def get_header(self):
    return [
        {"field": "id", "text": "ID"},
        {"field":"currency", "text": "Currency"},
        {"field":"description", "model": TBL_CURRENCY, "label": "currency_name", "text": "Description"},
        {"field":"debit_account", "text": "Debit Account"},
        {"field":"account_name", "model": self.A1, "label": "debit_account_name", "text": "Account Name"},
        {"field":"debit_coa", "text": "Debit COA"},
        {"field":"debit_coa", "text": "Debit COA", "label": "fake_debit_coa"},
        {"field":"", "concat":[
          {"field":"id", "model": self.C1},
          {"field":"account_title", "model": self.C1}
        ], "label": "debit_coa_name", "text": "Account Title"},
        {"field":"credit_account", "text": "Credit Account"},
        {"field":"account_name", "model": TBL_ACCOUNT, "label": "credit_account_name", "text": "Account Name"},
        {"field":"credit_coa", "text": "Debit COA", "label": "fake_credit_coa"},
        {"field":"credit_coa", "text": "Credit COA"},
        {"field":"", "concat":[
          {"field":"id", "model": TBL_CHART_OF_ACCOUNT},
          {"field":"account_title", "model": TBL_CHART_OF_ACCOUNT}
        ], "label": "credit_coa_name", "text": "Account Title"},
        {"field":"transaction_date", "text": "Transaction Date"},
        {"field":"transaction_code", "text": "Transaction Code"},
        {"field":"description", "model": TBL_TRANSACTION, "label": "transaction_name", "text": "Description"},
        {"field":"amount", "text": "Amount"},
        {"field":"lcy_amount", "text": "LCY Amount"},
        {"field":"exchange_rate", "text": "Exchange Rate"},
        {"field":"reference", "text": "Reference"},
        {"field":"note",  "text": "Note"},
        {"field":"purpose_id", "text": "Purpose"},
        {"field":"name", "model": TBL_PURPOSE, "label": "purpose_name", "text": "Purpose Name"},
        {"field":"attachment", "text": "Attachment"},
        {"label": "attachment_link", "concat": [{'field': 'attachment', 'separator': f"{os.getenv('APP_URL','')}/static/images/FundTransfer/" }], "text": "Attachment Link"},

    ]
    
  def get_list_query(self, model):
    return db.query(model).\
      outerjoin(self.A1, self.A1.id==model.debit_account).\
      outerjoin(self.C1, self.C1.id==model.debit_coa).\
      outerjoin(TBL_ACCOUNT, TBL_ACCOUNT.id==model.credit_account).\
      outerjoin(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id==model.credit_coa).\
      outerjoin(TBL_CURRENCY, TBL_CURRENCY.id==model.currency).\
      outerjoin(TBL_TRANSACTION, TBL_TRANSACTION.id==model.transaction_code). \
      outerjoin(TBL_PURPOSE, TBL_PURPOSE.id==model.purpose_id)
      
  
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
    
    if Account:
      CheckAccount = AV.checkCOAOfAccount(Account,DebitCOA)
      # print('CheckAccount',CheckAccount)
      if not CheckAccount[0]:
        Errors['debit_coa'] = CheckAccount[1]

      CheckAccount = AV.validateAccountBalance(Account, 'Dr', Amount)
      if not CheckAccount[0]:
        Errors['debit_coa'] = CheckAccount[1]

    CheckAccount = AV.validateCOABalance(DebitCOA, 'Dr', Amount, Branch=self.current_user.working_branch)
    # print('CheckAccount1',CheckAccount)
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
    # print('CheckAccount2=========',CreditCOA, 'Cr', Amount, self.current_user.working_branch)
    CheckAccount = AV.validateCOABalance(CreditCOA, 'Cr', Amount, Branch=self.current_user.working_branch)
    # print('CheckAccount3',CheckAccount)
    if not CheckAccount[0]:
      Errors['credit_coa'] = CheckAccount[1]
   
    # validate credit account
    if CrAccount:
      CheckAccount = AV.checkCOAOfAccount(CrAccount,CreditCOA)
      # print('CheckAccount4',CheckAccount)
      if not CheckAccount[0]:
        Errors['credit_account'] = CheckAccount[1]

      CheckAccount = AV.validateAccountBalance(CrAccount, 'Cr', Amount)
      # print('CheckAccount5',CheckAccount)
      if not CheckAccount[0]:
        Errors['credit_account'] = CheckAccount[1]
      
    TransactionDate	=	Dict.get('transaction_date','')
    # print('CheckAccount6')
    CheckAccount 	=	AV.checkTransactionDate(TransactionDate, Branch=self.current_user.working_branch)
    # print('CheckAccount6',CheckAccount)
    if not CheckAccount[0]:
      Errors['transaction_date'] = CheckAccount[1]
      
    if Errors:
      print(Errors)
      raise ValueError(Errors)
      # return_data = dict(
      #       status=False,
      #       title=core_lib.getLang('notice', {}, lang=lang),
      #       # module='Fund Transfer',
      #       message=core_lib.getLang('try_again_in_title', {}, lang=lang),
      #       error=Errors,
      #     )
      # return False, render_detail(**return_data)
    
    return True,''
 
  def before_save(self):
    cv = self.check_validation(self.item, self.lang)
    if not cv[0]:
      return cv
    
    exchange_rate = getRevaluationRate(self.item['currency'], db=db)
    self.item.update({
      'transaction_code': db.query(TBL_ACC_SETTING).first().fund_transfer_trans,
      'lcy_amount': Decimal(self.item['amount'])/exchange_rate,
      'exchange_rate': exchange_rate,
    })
    # check if module need auth or not
    if not self.get_num_of_auth():
      auth_data = [{
          'id': self.current_user.id,
          'status': 'APPROVED',
          'datetime': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }]
      Dict = dict(self.item)
      Dict.update({'branch_id': self.current_user.working_branch})
      Dict.update({'re_created_by': self.current_user.id})
      Dict.update({'re_created_at': datetime.now()})
      Dict.update({'authorization': auth_data})
      Dict.update({'module_type': 'FT'})
      print(Dict)
      aObj	=	at.ACCOUNTING_TOOL(db, **Dict)
      aObj.postDoubleEntry()

    return True,''
  
  def after_save(self):

    return True,''
  
  # 
  def after_approve(self):
    obj = db.query(TBL_FUND_TRANSFER).filter(TBL_FUND_TRANSFER.id==self.id).first()
    data = jsonable_encoder(obj)
    cv = self.check_validation(data, self.lang)
    if not cv[0]:
      return cv
    
    aObj	=	at.ACCOUNTING_TOOL(db, **data)
    aObj.postDoubleEntry()
    return True,''



crud = CUSTOM_CRUDAPI('FundTransfer','fund-transfer', TBL_FUND_TRANSFER,{},schema=FundTransferSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Fund Transfer'])
