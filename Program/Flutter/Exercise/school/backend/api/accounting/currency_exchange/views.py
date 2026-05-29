from decimal import Decimal
import math

from fastapi.encoders import jsonable_encoder
from api.accounting.account.models import TBL_ACCOUNT
from api.accounting.account_product.models import TBL_ACCOUNT_PRODUCT
from api.accounting.chart_of_account.models import TBL_CHART_OF_ACCOUNT
from api.accounting.transaction.models import TBL_TRANSACTION
from api.currency.models import TBL_CURRENCY
from api.purpose.models import TBL_PURPOSE
from api.user.models import TBL_USER_CASH_ACCOUNT
from core.security import get_current_user
from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *
from api.accounting.acc_setting.models import TBL_ACC_SETTING
import lib.accounting_tool as at
import lib.helper as helper
import lib.currency_lib as cl
import lib.datalib as dl
import lib.acc_validation as av
from api.accounting.account_product.schemas import AccountProductType
from sqlalchemy.orm import aliased

class CUSTOM_CRUDAPI(CRUDAPI):
  C1 = aliased(TBL_CHART_OF_ACCOUNT)
  A1 = aliased(TBL_ACCOUNT)
  CU1 = aliased(TBL_CURRENCY)
  
  def get_header(self):
    return [
        {"field": "id", "text": "ID"},
        {"field":"from_currency_id", "text":"From Currency"},
        {"field":"description", "model": TBL_CURRENCY, "label": "from_currency_name", "text": "From Currency Name"},
        {"field":"to_currency_id", "text":"To Currency"},
        {"field":"description", "model": TBL_CURRENCY, "label": "to_currency_name", "text": "To Currency Name"},
        {"field":"to_account_id","text":"To Account"},
        {"field":"account_name", "model": self.A1, "label": "to_account_name", "text": "To Account Name"},
        {"field":"from_account_id" , "text":"From Account"},
        {"field":"account_name", "model": TBL_ACCOUNT, "label": "from_account_name", "text": "From Account Name"},
        {"field":"transaction_date" ,"text":"Transaction Date"},
        {"field":"from_amount", "text":"From Amount"},
        {"field":"to_amount", "text":"To Amount"},
        {"field":"exchange_rate", "text":"Exchange Rate"},
        {"field":"lcy_amount", "text":"LCY Amount"},
        {"field":"gain_loss_amount", "text":"Gain Loss Amount"},
        {"field":"buy_rate", "text":"Buy Rate"},
        {"field":"sell_rate", "text":"Sale Rate"},
        {"field":"reference", "text":"Reference"},
        {"field":"note", "text":"Note"},
        {"field":"purpose_id", "text":"Purpose"},
        {"field":"name", "model": TBL_PURPOSE, "label": "purpose_name", "text": "Purpose Name"},
    ]
        
  def get_list_query(self, model):
    return db.query(model).\
      outerjoin(self.A1, self.A1.id==model.to_account_id).\
      outerjoin(TBL_ACCOUNT, TBL_ACCOUNT.id==model.from_account_id).\
      outerjoin(self.CU1, self.CU1.id==model.from_currency_id).\
      outerjoin(TBL_CURRENCY, TBL_CURRENCY.id==model.to_currency_id).\
      outerjoin(TBL_PURPOSE, TBL_PURPOSE.id==model.purpose_id)
      
      
  
  def check_validation(self, Dict={},lang=''):
    AV 				= av.ACC_VALIDATION()
    Errors    = {}
    
    ac_s_obj= helper.loadAccSettingObj(db)
    base_currency = ac_s_obj.base_currency
    to_currency_id = Dict.get('to_currency_id')
    from_currency_id = Dict.get('from_currency_id')
    
    if to_currency_id == from_currency_id:
      Errors = {'to_currency_id': 'To currency and from currency must be different.'}
    
    if to_currency_id != base_currency and from_currency_id != base_currency:
      Errors = {'to_currency_id': 'One of the currency must be base currency.'}
      
    fa_obj = db.query(TBL_ACCOUNT).get(Dict.get('from_account_id'))
    ta_obj = db.query(TBL_ACCOUNT).get(Dict.get('to_account_id'))
    
    if not fa_obj:
      Errors = {'from_account_id': 'Invalid from account.'}
    
    if not ta_obj:
      Errors = {'to_account_id': 'Invalid to account.'}
      
    if fa_obj and fa_obj.available_bal < Dict.get('from_amount'):
      Errors = {'from_amount': 'Insufficient balance in from account.'}
    
    if fa_obj and fa_obj.currency != from_currency_id:
      Errors = {'from_account_id': 'From account currency and from currency must be same.'}
    
    if ta_obj and ta_obj.currency != to_currency_id:
      Errors = {'to_account_id': 'To account currency and to currency must be same.'}
      
    TransDate	=	Dict.get('transaction_date','')
    CheckAccount 	=	AV.checkTransactionDate(TransDate, Branch=self.current_user.working_branch)
    if not CheckAccount[0]:
      Errors['transaction_date'] = CheckAccount[1]
      
    if Errors:
      return False, Errors
    
    return True,''
      
  
  def postExchange(self,data):
    try:
      '''
      from_currency_id: KHR
      from_amount: 40000
      to_currency_id: USD
      exchange_rate: 4000,4100,3900
      base_currency: USD
      system_rate: 4000
      ========================
      from_currency_id: USD
      from_amount: 10
      to_currency_id: KHR
      exchange_rate: 4000,4100,3900
      base_currency: USD
      system_rate: 4000
      '''
      accs_obj = db.query(TBL_ACC_SETTING).first()
      base_currency = accs_obj.base_currency
      gain_loss_amount = data.get('gain_loss_amount')
      ToAccount 	= data.get('to_account_id')
      FromAccount = data.get('from_account_id')
      buy_rate   = data.get('buy_rate')
      sell_rate  = data.get('sell_rate')
      exchange_rate = data.get('exchange_rate')

      TObj 	= db.query(TBL_ACCOUNT).get(ToAccount)
      ToCOA = TObj.chart_of_account

      FObj 	= db.query(TBL_ACCOUNT).get(FromAccount)
      FCOA 	= FObj.chart_of_account

      TransactionCode = accs_obj.buy_foreign_trans #buy
      
      DAmount				= data.get('from_amount')
      ResultAmount 	= data.get('to_amount')
      LAmount 		  = data.get('lcy_amount')

      if base_currency == data.get('to_currency_id'): 
        TransactionCode = accs_obj.sell_foreign_trans #sell
        Amount 		= ResultAmount # 9.75609756097561
        LCYAmount = ResultAmount # 9.75609756097561
        
      else:
        Amount 		= ResultAmount # 41000
        LCYAmount = cl.formatMoneyDecimal(ResultAmount/buy_rate, base_currency) # 10.25
      
      data.update({
        'currency' 				  : data.get('to_currency_id'),
        'chart_of_account' 	: ToCOA,
        'account_id' 			  : ToAccount,
        'transaction_date'  : data.get('transaction_date'),
        'transaction_code'  : TransactionCode,
        'amount' 					  : Amount,
        'lcy_amount' 			  : LCYAmount,
        'exchange_rate' 		: data.get('exchange_rate'),
        'debit_credit'			: 'Dr',
        'module_type' 			: 'CEX'
      })
      print(data, 'data dr' )
      at.ACCOUNTING_TOOL(db, **data).postAccounting()

      if base_currency == data.get('from_currency_id'): 
        Amount 		= LAmount # 10
        LCYAmount = LAmount # 10
        
      else:
        Amount 		= DAmount # 40000
        LCYAmount = cl.formatMoneyDecimal(DAmount/sell_rate, base_currency) # 10

      data.update({
        'currency' 				  : data.get('from_currency_id'),
        'chart_of_account' 	: FCOA,
        'account_id' 			  : FromAccount,
        'transaction_date'  : data.get('transaction_date'),
        'transaction_code'  : TransactionCode,
        'amount' 					  : Amount,
        'lcy_amount' 			  : LCYAmount,
        'exchange_rate' 		: data.get('exchange_rate'),
        'debit_credit'			: 'Cr',
        'module_type' 			: 'CEX'
      })
      print(data, 'data cr' )
      at.ACCOUNTING_TOOL(db, **data).postAccounting()
      
      if gain_loss_amount:
        coa = accs_obj.realize_gain_on_exchange_coa
        dr_cr = 'Cr'
        if gain_loss_amount < 0:
          coa = accs_obj.realize_loss_on_exchange_coa
          dr_cr = 'Dr'
          
        gain_loss_amount = abs(gain_loss_amount) # 0.24390243902439
        
        data.update({
          'currency' 				  : data.get('from_currency_id'),
          'chart_of_account' 	: coa,
          'account_id' 			  : '',
          'transaction_date'  : data.get('transaction_date'),
          'transaction_code'  : TransactionCode,
          'amount' 					  : gain_loss_amount,
          'lcy_amount' 			  : gain_loss_amount,
          'exchange_rate' 		: 1,
          'debit_credit'			: dr_cr,
          'module_type' 			: 'CEX'
        })
        print(data, 'data gl' )
        at.ACCOUNTING_TOOL(db, **data).postAccounting()
       
    except Exception as e:
      raise e

  def before_save(self):
    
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
      self.postExchange(Dict)

    return True,''

  
  def after_save(self):
    return True,''
      
  
  def after_approve(self):
    obj = db.query(TBL_CURRENCY_EXCHANGE).filter(TBL_CURRENCY_EXCHANGE.id==self.id).first()
    cv = self.check_validation(jsonable_encoder(obj), self.lang)
    if not cv[0]:
      return cv
    
    self.postExchange(jsonable_encoder(obj))

    return True,''
  
  # def before_update(self):
  #   obj = db.query(TBL_CURRENCY_EXCHANGE).filter(TBL_CURRENCY_EXCHANGE.id==self.id).first()
  #   if obj and obj.re_status == 'AUTH':
  #     return False, {'currency': core_lib.getLang('record_cannot_change', {}, lang=self.lang)}
      
  
  # def before_delete(self):
  #   obj = db.query(TBL_CURRENCY_EXCHANGE).filter(TBL_CURRENCY_EXCHANGE.id==self.id).first()
      
  #   if obj and obj.re_status == 'AUTH':
  #     return False, {'currency': core_lib.getLang('record_cannot_change', {}, lang=self.lang)}
    


crud = CUSTOM_CRUDAPI('CurrencyExchange','currency-exchange', TBL_CURRENCY_EXCHANGE,{},schema=CurrencyExchangeSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Currency Exchange'])

@app.get("/api/v1/wb/get-currency-exchange-buy-sale-rate", tags=['Currency Exchange']) 
def get_currency_exchange_buy_sale_rate(
    current_user: User = Depends(get_current_user), 
    from_currency_id: str = 'USD',
    to_currency_id: str = 'USD'
  ):
  try:
    as_obj = db.query(TBL_ACC_SETTING).first()
    currency_id = from_currency_id if as_obj.base_currency == to_currency_id else to_currency_id
    obj = db.query(
      TBL_CURRENCY.id,
      TBL_CURRENCY.description,
      TBL_CURRENCY.buy_rate,
      TBL_CURRENCY.sell_rate,
      TBL_CURRENCY.mid_rate,
      TBL_CURRENCY.reporting_rate,
      TBL_CURRENCY.gdt_rate,
      TBL_CURRENCY.minimum_unit,
      TBL_CURRENCY.decimal_place,
      TBL_CURRENCY.currency_sign,
      TBL_CURRENCY.revaluation_rate,
      TBL_CURRENCY.other_rate,
      TBL_CURRENCY.system_date
    ).filter(TBL_CURRENCY.id==currency_id).first()
    
    return obj.sell_rate if as_obj.base_currency == to_currency_id else obj.buy_rate
  
  except Exception as e:
    raise e
  
  finally:
    db.close()
    
    
@app.get("/api/v1/wb/get-currency-exchange-to-amount", tags=['Currency Exchange']) 
def get_currency_exchange_to_amount(
    current_user: User = Depends(get_current_user), 
    from_currency_id: str = 'USD',
    from_amount: Decimal = 0,
    to_currency_id: str = 'USD',
    exchange_rate: Decimal = 1,
    transaction_date: str = ''
  ):
  try:
    '''
    from_currency_id: KHR
    from_amount: 40000
    to_currency_id: USD
    exchange_rate: 4000,4100,3900
    base_currency: USD
    system_rate: 4000
    ========================
    from_currency_id: USD
    from_amount: 10
    to_currency_id: KHR
    exchange_rate: 4000,4100,3900
    base_currency: USD
    system_rate: 4000
    '''
    ac_s_obj      = db.query(TBL_ACC_SETTING).first()
    base_currency = ac_s_obj.base_currency
    f_currency    = from_currency_id if base_currency == to_currency_id else to_currency_id
    fc_obj        = db.query(TBL_CURRENCY).get(f_currency)
    buy_rate      = fc_obj.buy_rate
    sell_rate     = fc_obj.sell_rate
    f_rate        = buy_rate if base_currency == from_currency_id else sell_rate
    
    amount         = 0
    lcy_amount     = 0
    exc_lcy_amount = 0
    if base_currency == to_currency_id:
      amount = Decimal(cl.formatMoneyDecimal(from_amount / exchange_rate, to_currency_id)) # 40000 / 4100 = 9.75609756097561 = 9.76
      f_amount = Decimal(cl.formatMoneyDecimal(from_amount / f_rate, to_currency_id)) # 40000 / 4000 = 10
      lcy_amount = f_amount # 10
      gain_loss_amount = (amount - f_amount) # 9.75609756097561 - 10 = -0.24390243902439 = -0.24 loss
      exc_lcy_amount = amount # 9.75609756097561
      
    else:
      amount = Decimal(cl.formatMoneyDecimal(from_amount * exchange_rate, to_currency_id)) # 10 * 4100 = 41000
      lcy_amount = from_amount # 10
      f_amount = Decimal(cl.formatMoneyDecimal(from_amount * f_rate, to_currency_id)) # 10 * 4000 = 40000
      gain_loss_amount = (amount - f_amount) / f_rate # (41000 - 40000) / 4000 = 0.25 = gain
      exc_lcy_amount = amount / f_rate # 41000 / 4000 = 10.25
    
    return {
      "to_amount"       : amount,
      "lcy_amount"      : cl.formatNumber(lcy_amount, '.01'),
      "exc_lcy_amount"  : cl.formatNumber(exc_lcy_amount, '.01'),
      "gain_loss_amount": cl.formatNumber(gain_loss_amount, '.0000001'),
      "sell_rate"       : sell_rate,
      "buy_rate"        : buy_rate,
      "rate"            : f_rate
    }
  
  except Exception as e:
    raise e
  
  finally:
    db.close()    
    
class AccountType(Enum):
  Cash = 'Cash'
  Bank = 'Bank'
  
@app.get("/api/v1/wb/get-current-user-cash-account", tags=['Currency Exchange'])
@app.get("/api/v1/wb/get-current-user-cash-account/query", tags=['Currency Exchange'])
@app.get("/api/v1/wb/get-current-user-cash-account/query-list", tags=['Currency Exchange'])
def get_current_user_cash_account(
  current_user: User = Depends(get_current_user), 
  id: str = '',
  currency: str = '',
  search: str = '',
  type: AccountType = '',
  page: int = 1,
  size: int = 10
):
  try:
    a_obj = db.query(
        TBL_ACCOUNT.id, 
        TBL_ACCOUNT.id.label('value'), 
        TBL_ACCOUNT.account_name.label('title'), 
        TBL_ACCOUNT.available_bal, 
        TBL_ACCOUNT.chart_of_account, 
        func.concat(TBL_CHART_OF_ACCOUNT.id, ' ', TBL_CHART_OF_ACCOUNT.account_title).label('chart_of_account_name'),
        TBL_ACCOUNT.type, 
        TBL_ACCOUNT.currency 
      ).\
      outerjoin(TBL_CHART_OF_ACCOUNT, TBL_ACCOUNT.chart_of_account==TBL_CHART_OF_ACCOUNT.id).\
      join(TBL_USER_CASH_ACCOUNT, TBL_ACCOUNT.id==TBL_USER_CASH_ACCOUNT.account_id).\
      filter(TBL_USER_CASH_ACCOUNT.parent_id == current_user.id).\
      filter(TBL_ACCOUNT.branch_id == current_user.working_branch)
    
    if id:
      a_obj = a_obj.filter(TBL_ACCOUNT.id == id)
      
    if currency:
      a_obj = a_obj.filter(TBL_ACCOUNT.currency == currency)
    
    if type:
      if type == AccountType.Cash:
        a_obj = a_obj.filter(TBL_ACCOUNT.type.in_(["Vault","Till","Wallet","PettyCash"]))
      elif type == AccountType.Bank:
        a_obj = a_obj.filter(TBL_ACCOUNT.type.in_(["Bank"]))
        
    if search:
      a_obj = a_obj.filter(or_(TBL_ACCOUNT.account_name.ilike(f'%{search}%'),
                               TBL_ACCOUNT.id.ilike(f'%{search}%'))
                          )
    return response_accounts_object(a_obj, page, size)
  except Exception as e:
    raise e

@app.get("/api/v1/wb/get-all-cash-account-for-working-branch", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-all-cash-account-for-working-branch/query", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-all-cash-account-for-working-branch/query-list", tags=['Currency Exchange']) 
def get_all_cash_account(
  current_user: User = Depends(get_current_user), 
  id: str = '',
  currency: str = '',
  search: str = '',
  page: int = 1,
  size: int = 10
  ):
  try:
    a_obj = db.query(
        TBL_ACCOUNT.id, 
        TBL_ACCOUNT.id.label('value'), 
        TBL_ACCOUNT.account_name.label('title'), 
        TBL_ACCOUNT.available_bal, 
        TBL_ACCOUNT.chart_of_account, 
        TBL_CHART_OF_ACCOUNT.account_title.label('chart_of_account_name'),
        TBL_ACCOUNT.type, 
        TBL_ACCOUNT.currency 
      ).\
      outerjoin(TBL_CHART_OF_ACCOUNT, TBL_ACCOUNT.chart_of_account==TBL_CHART_OF_ACCOUNT.id).\
      filter(TBL_ACCOUNT.type.in_(["Vault","Till","Wallet", "PettyCash"])).\
      filter(TBL_ACCOUNT.branch_id == current_user.working_branch)
    
    if id:
      a_obj = a_obj.filter(TBL_ACCOUNT.id == id)
      
    if currency:
      a_obj = a_obj.filter(TBL_ACCOUNT.currency == currency)
       
    if search:
      a_obj = a_obj.filter(or_(TBL_ACCOUNT.account_name.ilike(f'%{search}%'),
                               TBL_ACCOUNT.id.ilike(f'%{search}%'))
                          )
      
    return response_accounts_object(a_obj, page, size)
  except Exception as e:
    raise e
  
@app.get("/api/v1/wb/get-all-draw-down-for-working-branch", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-all-draw-down-for-working-branch/query", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-all-draw-down-for-working-branch/query-list", tags=['Currency Exchange']) 
def get_all_draw_down_account(
    current_user: User = Depends(get_current_user), 
    id: str = '',
    currency: str = '',
    search: str = '',
    page: int = 1,
    size: int = 10
  ):
  try:
    a_obj = db.query(
        TBL_ACCOUNT.id, 
        TBL_ACCOUNT.id.label('value'), 
        TBL_ACCOUNT.account_name.label('title'), 
        TBL_ACCOUNT.available_bal, 
        TBL_ACCOUNT.chart_of_account, 
        TBL_CHART_OF_ACCOUNT.account_title.label('chart_of_account_name'),
        TBL_ACCOUNT.type, 
        TBL_ACCOUNT.currency 
      ).\
      outerjoin(TBL_CHART_OF_ACCOUNT, TBL_ACCOUNT.chart_of_account==TBL_CHART_OF_ACCOUNT.id).\
      filter(TBL_ACCOUNT.type.in_(["DrawDown"])).\
      filter(TBL_ACCOUNT.branch_id == current_user.working_branch)
    
    if id:
      a_obj = a_obj.filter(TBL_ACCOUNT.id == id)
      
    if currency:
      a_obj = a_obj.filter(TBL_ACCOUNT.currency == currency)
      
    if search:
      a_obj = a_obj.filter(or_(TBL_ACCOUNT.account_name.ilike(f'%{search}%'),
                               TBL_ACCOUNT.id.ilike(f'%{search}%'))
                          )
      
    total = a_obj.count()
    t_page = math.ceil(total / size)
    a_obj = a_obj.limit(size).offset((page-1)*size).all()
      
    return response_accounts_object(a_obj, page, size)
  except Exception as e:
    raise e
  
@app.get("/api/v1/wb/get-all-e-wallet-for-working-branch", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-all-e-wallet-for-working-branch/query", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-all-e-wallet-for-working-branch/query-list", tags=['Currency Exchange']) 
def get_all_e_wallet_account(
    current_user: User = Depends(get_current_user), 
    id: str = '',
    currency: str = '',
    search: str = '',
    page: int = 1,
    size: int = 10
  ):
  try:
    a_obj = db.query(
        TBL_ACCOUNT.id, 
        TBL_ACCOUNT.id.label('value'), 
        TBL_ACCOUNT.account_name.label('title'), 
        TBL_ACCOUNT.available_bal, 
        TBL_ACCOUNT.chart_of_account, 
        TBL_CHART_OF_ACCOUNT.account_title.label('chart_of_account_name'),
        TBL_ACCOUNT.type, 
        TBL_ACCOUNT.currency 
      ).\
      outerjoin(TBL_CHART_OF_ACCOUNT, TBL_ACCOUNT.chart_of_account==TBL_CHART_OF_ACCOUNT.id).\
      filter(TBL_ACCOUNT.type.in_(["EWallet"])).\
      filter(TBL_ACCOUNT.branch_id == current_user.working_branch)
    if id:
      a_obj = a_obj.filter(TBL_ACCOUNT.id == id)
      
    if currency:
      a_obj = a_obj.filter(TBL_ACCOUNT.currency == currency)
       
    if search:
      a_obj = a_obj.filter(or_(TBL_ACCOUNT.account_name.ilike(f'%{search}%'),
                               TBL_ACCOUNT.id.ilike(f'%{search}%'))
                          )
    
    return response_accounts_object(a_obj, page, size)
  except Exception as e:
    raise e
  
@app.get("/api/v1/wb/get-all-external-account-for-working-branch", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-all-external-account-for-working-branch/query", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-all-external-account-for-working-branch/query-list", tags=['Currency Exchange']) 
def get_all_external_account(
    current_user: User = Depends(get_current_user), 
    id: str = '',
    currency: str = '',
    search: str = '',
    size: int = 10,
    page: int = 1,
  ):
  try:
    obj = db.query(
        TBL_ACCOUNT.id, 
        TBL_ACCOUNT.id.label('value'), 
        TBL_ACCOUNT.account_name.label('title'), 
        TBL_ACCOUNT.available_bal, 
        TBL_ACCOUNT.chart_of_account, 
        TBL_CHART_OF_ACCOUNT.account_title.label('chart_of_account_name'),
        TBL_ACCOUNT.type, 
        TBL_ACCOUNT.currency 
      ).\
      outerjoin(TBL_CHART_OF_ACCOUNT, TBL_ACCOUNT.chart_of_account==TBL_CHART_OF_ACCOUNT.id).\
      filter(TBL_ACCOUNT.type.in_(["EWallet","DrawDown"])).\
      filter(TBL_ACCOUNT.branch_id == current_user.working_branch)
    
    if id:
      obj = obj.filter(TBL_ACCOUNT.id == id)
      
    if currency:
      obj = obj.filter(TBL_ACCOUNT.currency == currency)
      
    if search:
      obj = obj.filter(or_(TBL_ACCOUNT.account_name.ilike(f'%{search}%'),
                           TBL_ACCOUNT.id.ilike(f'%{search}%')))
                       
      
    return response_accounts_object(obj, page, size)
  except Exception as e:
    raise e
    
  
  
@app.get("/api/v1/wb/get-all-account-for-working-branch", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-all-account-for-working-branch/query", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-all-account-for-working-branch/query-list", tags=['Currency Exchange']) 
def get_all_account(
    current_user: User = Depends(get_current_user), 
    id: str = '',
    currency: str = 'USD',
    search: str = '',
    size: int = 10,
    page: int = 1,
  ):
  try:
    a_obj = db.query(
        TBL_ACCOUNT.id, 
        TBL_ACCOUNT.id.label('value'), 
        TBL_ACCOUNT.account_name.label('title'), 
        TBL_ACCOUNT.available_bal, 
        TBL_ACCOUNT.chart_of_account, 
        func.concat(TBL_CHART_OF_ACCOUNT.id, ' ', TBL_CHART_OF_ACCOUNT.account_title).label('chart_of_account_name'),
        TBL_ACCOUNT.type, 
        TBL_ACCOUNT.currency 
      ).\
      outerjoin(TBL_CHART_OF_ACCOUNT, TBL_ACCOUNT.chart_of_account==TBL_CHART_OF_ACCOUNT.id).\
      filter(TBL_ACCOUNT.branch_id == current_user.working_branch)
    
    if id:
      a_obj = a_obj.filter(TBL_ACCOUNT.id == id)
      
    if currency:
      a_obj = a_obj.filter(TBL_ACCOUNT.currency == currency)
      
    if search:
      a_obj = a_obj.filter(or_(TBL_ACCOUNT.account_name.ilike(f'%{search}%'),
                               TBL_ACCOUNT.id.ilike(f'%{search}%')))
       
    return response_accounts_object(a_obj, page, size)
  except Exception as e:
    raise e
  
@app.get("/api/v1/wb/get-all-bank-account-for-working-branch", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-all-bank-account-for-working-branch/query", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-all-bank-account-for-working-branch/query-list", tags=['Currency Exchange']) 
def get_all_bank_account(
    current_user: User = Depends(get_current_user), 
    id: str = '',
    currency: str = '',
    search: str = '',
    page: int = 1,
    size: int = 10
  ):
  try:
    a_obj = db.query(
        TBL_ACCOUNT.id, 
        TBL_ACCOUNT.id.label('value'), 
        TBL_ACCOUNT.account_name.label('title'), 
        TBL_ACCOUNT.available_bal, 
        TBL_ACCOUNT.chart_of_account, 
        TBL_CHART_OF_ACCOUNT.account_title.label('chart_of_account_name'),
        TBL_ACCOUNT.type, 
        TBL_ACCOUNT.currency 
      ).\
      outerjoin(TBL_CHART_OF_ACCOUNT, TBL_ACCOUNT.chart_of_account==TBL_CHART_OF_ACCOUNT.id).\
      filter(TBL_ACCOUNT.type.in_(["Bank"])).\
      filter(TBL_ACCOUNT.branch_id == current_user.working_branch)
    
    if id:
      a_obj = a_obj.filter(TBL_ACCOUNT.id == id)
      
    if currency:
      a_obj = a_obj.filter(TBL_ACCOUNT.currency == currency)
      
    if search:
      a_obj = a_obj.filter(or_(TBL_ACCOUNT.account_name.ilike(f'%{search}%')),
                           TBL_ACCOUNT.id.ilike(f'%{search}%'))
      
    return response_accounts_object(a_obj, page, size)
  except Exception as e:
    raise e

@app.get("/api/v1/wb/get-sub-chart-of-account", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-sub-chart-of-account/query", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-sub-chart-of-account/query-list", tags=['Currency Exchange']) 
def get_all_chart_of_account(
    current_user: User = Depends(get_current_user), 
    currency: str = 'USD',
    id: str = '',
    search: str = '',
    page: int = 1,
    size: int = 10
  ):
  try:
    obj = db.query(
        TBL_CHART_OF_ACCOUNT.id, 
        TBL_CHART_OF_ACCOUNT.id.label('value'), 
        func.concat(TBL_CHART_OF_ACCOUNT.id, ' ', TBL_CHART_OF_ACCOUNT.account_title).label('title'), 
        TBL_CHART_OF_ACCOUNT.balance_side, 
        TBL_CHART_OF_ACCOUNT.account_classification, 
        TBL_CHART_OF_ACCOUNT.main_account, 
        TBL_CHART_OF_ACCOUNT.currency 
      ).\
      filter(TBL_CHART_OF_ACCOUNT.main_account!="").\
      filter(TBL_CHART_OF_ACCOUNT.main_account!=None)
      
    excluded_coa = helper.loadExcludedCOA(db)
    if excluded_coa:
      obj = obj.filter(~TBL_CHART_OF_ACCOUNT.id.in_(excluded_coa))
    
    if id:
      obj = obj.filter(TBL_CHART_OF_ACCOUNT.id==id)
    
    if currency:
      obj = obj.filter(TBL_CHART_OF_ACCOUNT.currency==currency)
      
    if search:
      obj = obj.filter(or_(TBL_CHART_OF_ACCOUNT.account_title.ilike(f'%{search}%'),
                           TBL_CHART_OF_ACCOUNT.id.ilike(f'%{search}%')))
      
    return response_accounts_object(obj, page, size)
  except Exception as e:
    raise e
  
  finally:
    db.close()
    
@app.get("/api/v1/wb/get-currency-exchange-rate", tags=['Currency Exchange']) 
def get_currency_exchange_rate(
    current_user: User = Depends(get_current_user), 
    invoice_currency_id: str = 'USD',
    paid_currency_id: str = 'USD',
    transaction_date: str = ''
  ):
  try:
    if invoice_currency_id == paid_currency_id:
      return 1
    
    else:
      return helper.getRevaluationRate(invoice_currency_id, transaction_date, db)
  
  except Exception as e:
    raise e
  
  finally:
    db.close()

@app.get("/api/v1/wb/get-exchange-rate-by-currency", tags=['Currency Exchange']) 
def get_currency_exchange_rate_by_currency(
    current_user: User = Depends(get_current_user), 
    currency_id: str = 'USD'
):
  try:
    obj = db.query(
      TBL_CURRENCY.id,
      TBL_CURRENCY.description,
      TBL_CURRENCY.buy_rate,
      TBL_CURRENCY.sell_rate,
      TBL_CURRENCY.mid_rate,
      TBL_CURRENCY.reporting_rate,
      TBL_CURRENCY.gdt_rate,
      TBL_CURRENCY.minimum_unit,
      TBL_CURRENCY.decimal_place,
      TBL_CURRENCY.currency_sign,
      TBL_CURRENCY.revaluation_rate,
      TBL_CURRENCY.other_rate,
      TBL_CURRENCY.system_date
    ).filter(TBL_CURRENCY.id==currency_id).first()
    
    return jsonable_encoder(obj)
  
  except Exception as e:
    raise e
  
  finally:
    db.close()

@app.get("/api/v1/wb/get-revaluation-rate-by-currency", tags=['Currency Exchange']) 
def get_revaluation_rate_by_currency(
    current_user: User = Depends(get_current_user), 
    currency_id: str = 'USD',
    transaction_date: str = ''
  ):
  try:
    return helper.getRevaluationRate(currency_id, transaction_date, db)
  
  except Exception as e:
    raise e
  
  finally:
    db.close()   
    
@app.get("/api/v1/wb/get-lcy-amount", tags=['Currency Exchange']) 
def get_lcy_amount(
    current_user: User = Depends(get_current_user), 
    currency_id: str = 'USD',
    amount: Decimal = 0,
    transaction_date: str = ''
  ):
  try:
    rate = helper.getRevaluationRate(currency_id, transaction_date, db)
    lcy_amount = amount / rate
    return lcy_amount
  
  except Exception as e:
    raise e
  
  finally:
    db.close() 
    
    
@app.get("/api/v1/wb/get-lcy-amount-and-gain-loss-amount", tags=['Currency Exchange']) 
def get_lcy_amount(
    current_user: User = Depends(get_current_user), 
    transaction_date: str = '',
    exchange_rate: Decimal = 1,
    currency_id: str = 'USD',
    amount: Decimal = 0
  ):
  try:
    rate             = helper.getRevaluationRate(currency_id, transaction_date, db)
    as_obj           = db.query(TBL_ACC_SETTING).first()
    base_currency    = as_obj.base_currency
    lcy_amount       = 0
    gain_loss_amount = 0
    
    if base_currency == currency_id:
      lcy_amount      = amount
      exchange_amount = amount
      exchange_rate   = 1
      
    else:
      lcy_amount      = cl.formatNumber(amount / rate, '.01')
      exchange_amount = cl.formatNumber(amount / exchange_rate, '.01')
      
      if rate != exchange_rate:
        gain_loss_amount = exchange_amount - lcy_amount
        
    return {
      "lcy_amount"      : lcy_amount,
      "exchange_rate"   : exchange_rate,
      "exc_lcy_amount"  : exchange_amount,
      "gain_loss_amount": cl.formatNumber(gain_loss_amount, '.01'),
    }
  
  except Exception as e:
    raise e
  
  finally:
    db.close()            
    
    
@app.get("/api/v1/wb/get-all-till-account-for-working-branch", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-all-till-account-for-working-branch/query", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-all-till-account-for-working-branch/query-list", tags=['Currency Exchange']) 
def get_all_till_account(
  current_user: User = Depends(get_current_user), 
  id: str = '',
  currency: str = '',
  search: str = '',
  exclude_account_id: str = '',
  page: int = 1,
  size: int = 10
  ):
  try:
    a_obj = db.query(
        TBL_ACCOUNT.id, 
        TBL_ACCOUNT.id.label('value'), 
        TBL_ACCOUNT.account_name.label('title'), 
        TBL_ACCOUNT.available_bal, 
        TBL_ACCOUNT.chart_of_account, 
        TBL_CHART_OF_ACCOUNT.account_title.label('chart_of_account_name'),
        TBL_ACCOUNT.type, 
        TBL_ACCOUNT.currency 
      ).\
      outerjoin(TBL_CHART_OF_ACCOUNT, TBL_ACCOUNT.chart_of_account==TBL_CHART_OF_ACCOUNT.id).\
      filter(TBL_ACCOUNT.type.in_(["Till"])).\
      filter(TBL_ACCOUNT.branch_id == current_user.working_branch)
    
    if id:
      a_obj = a_obj.filter(TBL_ACCOUNT.id == id)
      
    if currency:
      a_obj = a_obj.filter(TBL_ACCOUNT.currency == currency)
       
    if search:
      a_obj = a_obj.filter(or_(TBL_ACCOUNT.account_name.ilike(f'%{search}%'),
                               TBL_ACCOUNT.id.ilike(f'%{search}%'))
                          )
    if exclude_account_id:
      a_obj = a_obj.filter(TBL_ACCOUNT.id!=exclude_account_id)

    return response_accounts_object(a_obj, page, size)
  except Exception as e:
    raise e    
  
@app.get("/api/v1/wb/get-all-vault-account-for-working-branch", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-all-vault-account-for-working-branch/query", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-all-vault-account-for-working-branch/query-list", tags=['Currency Exchange']) 
def get_all_vault_account(
  current_user: User = Depends(get_current_user), 
  id: str = '',
  currency: str = '',
  search: str = '',
  exclude_account_id: str = '',
  page: int = 1,
  size: int = 10
  ):
  try:
    a_obj = db.query(
        TBL_ACCOUNT.id, 
        TBL_ACCOUNT.id.label('value'), 
        TBL_ACCOUNT.account_name.label('title'), 
        TBL_ACCOUNT.available_bal, 
        TBL_ACCOUNT.chart_of_account, 
        TBL_CHART_OF_ACCOUNT.account_title.label('chart_of_account_name'),
        TBL_ACCOUNT.type, 
        TBL_ACCOUNT.currency 
      ).\
      outerjoin(TBL_CHART_OF_ACCOUNT, TBL_ACCOUNT.chart_of_account==TBL_CHART_OF_ACCOUNT.id).\
      filter(TBL_ACCOUNT.type.in_(["Vault"])).\
      filter(TBL_ACCOUNT.branch_id == current_user.working_branch)
    
    if id:
      a_obj = a_obj.filter(TBL_ACCOUNT.id == id)
      
    if currency:
      a_obj = a_obj.filter(TBL_ACCOUNT.currency == currency)
       
    if search:
      a_obj = a_obj.filter(or_(TBL_ACCOUNT.account_name.ilike(f'%{search}%'),
                               TBL_ACCOUNT.id.ilike(f'%{search}%'))
                          )
    if exclude_account_id:
      a_obj = a_obj.filter(TBL_ACCOUNT.id!=exclude_account_id)
       
    return response_accounts_object(a_obj, page, size)
  except Exception as e:
    raise e
  

@app.get("/api/v1/wb/get-current-user-till-account-for-working-branch", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-current-user-till-account-for-working-branch/query", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-current-user-till-account-for-working-branch/query-list", tags=['Currency Exchange']) 
def get_current_user_till_account(
  current_user: User = Depends(get_current_user), 
  id: str = '',
  currency: str = '',
  search: str = '',
  page: int = 1,
  size: int = 10
):
  try:
    obj = get_current_user_accounts(current_user, id, currency, search, ["Till"])
    return response_accounts_object(obj, page, size)
  except Exception as e:
    raise e      

@app.get("/api/v1/wb/get-current-user-vault-account-for-working-branch", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-current-user-vault-account-for-working-branch/query", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-current-user-vault-account-for-working-branch/query-list", tags=['Currency Exchange']) 
def get_current_user_vault_account(
  current_user: User = Depends(get_current_user), 
  id: str = '',
  currency: str = '',
  search: str = '',
  page: int = 1,
  size: int = 10
):
  try:
    a_obj  = get_current_user_accounts(current_user, id, currency, search, ["Vault"])
    return response_accounts_object(a_obj, page, size)
  except Exception as e:
    raise e         
    
@app.get("/api/v1/wb/get-current-user-accounts-for-working-branch", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-current-user-accounts-for-working-branch/query", tags=['Currency Exchange']) 
@app.get("/api/v1/wb/get-current-user-accounts-for-working-branch/query-list", tags=['Currency Exchange']) 
def get_current_user_accounts_for_current_branch(
  current_user: User = Depends(get_current_user), 
  id: str = '',
  currency: str = '',
  search: str = '',
  page: int = 1,
  size: int = 10
):
  try:
    obj = get_current_user_accounts(current_user, id, currency, search)
    return response_accounts_object(obj, page, size)
  except Exception as e:
    raise e      
        
def get_current_user_accounts(current_user, id='', currency='', search='', types=[]):
  obj = db.query(
      TBL_ACCOUNT.id, 
      TBL_ACCOUNT.id.label('value'), 
      TBL_ACCOUNT.account_name.label('title'), 
      TBL_ACCOUNT.balance, 
      TBL_ACCOUNT.available_bal, 
      TBL_ACCOUNT.chart_of_account, 
      TBL_CHART_OF_ACCOUNT.account_title.label('chart_of_account_name'),
      TBL_ACCOUNT.type, 
      TBL_ACCOUNT.currency 
    ).\
    outerjoin(TBL_CHART_OF_ACCOUNT, TBL_ACCOUNT.chart_of_account==TBL_CHART_OF_ACCOUNT.id).\
    join(TBL_USER_CASH_ACCOUNT, TBL_ACCOUNT.id==TBL_USER_CASH_ACCOUNT.account_id).\
    filter(TBL_USER_CASH_ACCOUNT.parent_id == current_user.id).\
    filter(TBL_ACCOUNT.branch_id == current_user.working_branch)
  
  if types:
    obj = obj.filter(TBL_ACCOUNT.type.in_(types))
    
  if id:
    obj = obj.filter(TBL_ACCOUNT.id == id)
    
  if currency:
    obj = obj.filter(TBL_ACCOUNT.currency == currency)
      
  if search:
    obj = obj.filter(or_(TBL_ACCOUNT.account_name.ilike(f'%{search}%'), TBL_ACCOUNT.id.ilike(f'%{search}%')))
     
  return obj

def response_accounts_object(obj, page, size):
  total  = obj.count()
  t_page = math.ceil(total / size)
  obj    = obj.limit(size).offset((page-1)*size).all()
  
  if obj:
    return {
      'ok'     : True,
      'status' : 200,
      'title'  : 'List Accounts',
      "message": 'Data retrieved successful',
      "error"  : {},
      'data'   : {
        'lists'    : jsonable_encoder(obj),
        'meta_data': {
          'total'       : total,
          'size'        : size,
          'current_page': page,
          'total_page'  : t_page
        }
      },
      "request_id": app.state.request_id
    }
  else:
    return {
      'ok'        : False,
      'status'    : 404,
      'title'     : 'All Accounts',
      "message"   : 'Data not found',
      "error"     : {},
      'data'      : {},
      "request_id": app.state.request_id
    }