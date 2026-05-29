from decimal import Decimal
from api.accounting.account.models import TBL_ACCOUNT
from api.accounting.account_product.models import TBL_ACCOUNT_PRODUCT
from api.accounting.chart_of_account.models import TBL_CHART_OF_ACCOUNT
from api.accounting.fund_withdrawal.models import TBL_FUND_WITHDRAWAL
from api.accounting.transaction.models import TBL_TRANSACTION
from api.user.models import TBL_USER_CASH_ACCOUNT
from lib.render_api import render_fail_validation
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

class CUSTOM_CRUDAPI(CRUDAPI):
  C1 = aliased(TBL_CHART_OF_ACCOUNT)
  A1 = aliased(TBL_ACCOUNT)
  
  def get_header(self):
    return [
        {"field": "id", "text": "ID"},
        {"field":"currency"},
        {"field":"description", "model": TBL_CURRENCY, "label": "currency_name", "text": "Description"},
        {"field":"debit_account"},
        {"field":"account_name", "model": self.A1, "label": "debit_account_name", "text": "Account Name"},
        {"field":"debit_coa"},
        {"field":"account_title", "model": self.C1, "label": "debit_coa_name", "text": "Account Title"},
        {"field":"credit_account"},
        {"field":"account_name", "model": TBL_ACCOUNT, "label": "credit_account_name", "text": "Account Name"},
        {"field":"credit_coa"},
        {"field":"account_title", "model": TBL_CHART_OF_ACCOUNT, "label": "credit_coa_name", "text": "Account Title"},
        {"field":"transaction_date"},
        {"field":"transaction_code"},
        {"field":"description", "model": TBL_TRANSACTION, "label": "transaction_name", "text": "Description"},
        {"field":"amount"},
        {"field":"lcy_amount"},
        {"field":"exchange_rate"},
        {"field":"reference"},
        {"field":"note"},
        {"field":"purpose"}
    ]
    
  def get_list_query(self, model):
    return db.query(model).\
      outerjoin(self.C1, self.C1.id==model.debit_coa).\
      outerjoin(self.A1, self.A1.id==model.debit_account).\
      outerjoin(TBL_ACCOUNT, TBL_ACCOUNT.id==model.credit_account).\
      outerjoin(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id==model.credit_coa).\
      outerjoin(TBL_CURRENCY, TBL_CURRENCY.id==model.currency).\
      outerjoin(TBL_TRANSACTION, TBL_TRANSACTION.id==model.transaction_code)
      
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
    ObjCOA 		=	db.query(TBL_CHART_OF_ACCOUNT).\
                filter(
                  TBL_CHART_OF_ACCOUNT.id==DebitCOA,
                  TBL_CHART_OF_ACCOUNT.currency==Currency
                ).\
                first()
    print(ObjCOA, 'ObjCOA', Currency, 'Currency', DebitCOA, 'DebitCOA')
    if not ObjCOA:
      Errors['debit_coa'] = core_lib.getLang('currency_and_coa_is_not_match', {}, lang=lang) 
    
    if APObj and Account == '':
        Errors['debit_coa'] = core_lib.getLang('this_coa_require_account', {}, lang=lang) 
    
    if Account:
      CheckAccount = AV.checkCOAOfAccount(Account,DebitCOA, lang=lang)
      if not CheckAccount[0]:
        print(Account,DebitCOA,CheckAccount[1], 'CheckAccount[1]')
        Errors['debit_coa'] = CheckAccount[1]

      CheckAccount = AV.validateAccountBalance(Account, 'Dr', Amount, lang=lang)
      if not CheckAccount[0]:
        Errors['debit_coa'] = CheckAccount[1]

    CheckAccount = AV.validateCOABalance(DebitCOA, 'Dr', Amount, Branch=self.current_user.working_branch, lang=lang)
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
      Errors['credit_coa'] = core_lib.getLang('currency_and_coa_is_not_match', {}, lang=lang)
    
    if APObj and CrAccount == '':
      Errors['credit_coa'] = core_lib.getLang('this_coa_require_account', {}, lang=lang)
    
    CheckAccount = AV.validateCOABalance(CreditCOA, 'Cr', Amount, Branch=self.current_user.working_branch, lang=lang)
    if not CheckAccount[0]:
      Errors['credit_coa'] = CheckAccount[1]
   
    # validate credit account
    if CrAccount:
      CheckAccount = AV.checkCOAOfAccount(CrAccount,CreditCOA, lang=lang)
      if not CheckAccount[0]:
        Errors['credit_account'] = CheckAccount[1]

      CheckAccount = AV.validateAccountBalance(CrAccount, 'Cr', Amount, lang=lang)
      if not CheckAccount[0]:
        Errors['credit_account'] = CheckAccount[1]
      
    TransactionDate	=	Dict.get('transaction_date','')
    CheckAccount 	=	AV.checkTransactionDate(TransactionDate, Branch=self.current_user.working_branch, lang=lang)
    if not CheckAccount[0]:
      Errors['transaction_date'] = CheckAccount[1]
      
    if Errors:
      return_data = dict(
            lang=lang,
            message=core_lib.getLang('try_again_in_title', {}, lang=lang),
            errors=Errors,
          )
      return False, render_fail_validation(**return_data)
    
    return True,''
 
  def before_save(self):
    
    exchange_rate = getRevaluationRate(self.item['currency'], db=db)
    cashAccObj = db.query(TBL_USER_CASH_ACCOUNT.account_id,TBL_ACCOUNT.chart_of_account).\
      join(TBL_ACCOUNT, TBL_ACCOUNT.id==TBL_USER_CASH_ACCOUNT.account_id).\
      filter(TBL_USER_CASH_ACCOUNT.parent_id==self.current_user.id).\
      filter(TBL_USER_CASH_ACCOUNT.currency_id==self.item['currency']).\
      filter(TBL_USER_CASH_ACCOUNT.branch_id==self.current_user.working_branch).\
      order_by(TBL_ACCOUNT.type.asc()).\
      all()
      
    acc_list = [a.account_id for a in cashAccObj]
      
    if not self.item['credit_account'] in acc_list:
      return False, render_fail_validation(
        lang=self.lang,
        message=core_lib.getLang('no_cash_account', {}, lang=self.lang),
        errors={'credit_account': core_lib.getLang('no_cash_account_for_this_currency_for_current_user', {}, lang=self.ang)}
      )
      
    accObj = db.query(TBL_ACCOUNT).filter(TBL_ACCOUNT.id==self.item['debit_account']).first()
    if not accObj:
      return False, render_fail_validation(
        lang=self.lang,
        message=core_lib.getLang('no_account', {}, lang=self.lang),
        errors={'debit_account': core_lib.getLang('account_not_found', {}, lang=self.lang)}
      )
      
    # print(accObj.chart_of_account,accObj.id, 'accObj.chart_of_account') 
    # print(cashAccObj, 'cashAccObj', cashAccObj.account_id, 'cashAccObj.account_id', cashAccObj.chart_of_account, 'cashAccObj.chart_of_account')
    self.item.update({
      'transaction_code': db.query(TBL_ACC_SETTING).first().fund_withdrawal_trans,
      'lcy_amount': Decimal(self.item['amount'])/exchange_rate,
      'exchange_rate': exchange_rate,
      # 'credit_account': cashAccObj.account_id,
      # 'credit_coa': cashAccObj.chart_of_account,
      # 'debit_coa': accObj.chart_of_account,
    })
    
    cv = self.check_validation(self.item, self.lang)
    if not cv[0]:
      return cv
    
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
      Dict.update({'module_type': 'FW'})
      
      aObj	=	at.ACCOUNTING_TOOL(db, **Dict)
      aObj.postDoubleEntry()

    return True,''
  
  
  
  def after_approve(self):
    obj = db.query(TBL_FUND_WITHDRAWAL).filter(TBL_FUND_WITHDRAWAL.id==self.id).first()
    data = dl.convertObjToDict(obj)
    cv = self.check_validation(data, self.lang)
    if not cv[0]:
      return cv
    
    aObj	=	at.ACCOUNTING_TOOL(db, **data)
    aObj.postDoubleEntry()
    return True,''



crud = CUSTOM_CRUDAPI('FundWithdrawal','fund-withdrawal', TBL_FUND_WITHDRAWAL,{},schema=FundWithdrawalSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Fund Withdrawal'])
