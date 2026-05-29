from datetime import datetime
from api.accounting.account_product.models import TBL_ACCOUNT_PRODUCT
from api.accounting.chart_of_account.models import TBL_CHART_OF_ACCOUNT
from api.accounting.consolidated_balance.models import TBL_ACCOUNT_ENTRY
from api.branch.models import TBL_BRANCH
from api.currency.models import TBL_CURRENCY
from api.customer.models import TBL_CUSTOMER
from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *

class CUSTOM_CRUDAPI(CRUDAPI):
  query_fields = ['account_name']
  addons_fields = ['chart_of_account']
  
  def before_save(self):
    return True, ''
  
  def get_header(self):
    return [
        {"field": "id", "text": "ID"},
        {"field": "account_name", "text": "Account Name"},
        {"field": "currency", "text": "Currency"},
        {"field": "branch_id", "text": "Branch"},
        {"field": "chart_of_account", "text": "Chart Of Account"},
        {"field": "balance", "text": "Balance"},
        {"field": "available_bal", "text": "Available Balance"},
        {"field": "blocked_bal", "text": "Blocked Balance"},
        {"field": "account_status", "text": "Account Status"},
        {"field": "closing_date", "text": "Closing Date"},
        {"field": "block", "text": "Block"},
        {"field": "block_reason", "text": "Block Reason"},
        {"field": "last_tran_date", "text": "Last Tran Date"},
        {"field": "allow_negative", "text": "Allow Negative"},
    ]

crud = CUSTOM_CRUDAPI('Account','account', TBL_ACCOUNT,{},schema=AccountSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Account'])



class VAULT_CRUDAPI(CRUDAPI):
  filters = [{"field": "type", "operation": "==", "value": "Vault"}]
  def get_header(self):
    return [
        {"field": "id", "text": "ID"},
        {"field": "account_name", "text": "Account Name"},
        {"field": "currency", "text": "Currency"},
        {"field": "description", "model": TBL_CURRENCY, "label":"currency_name", "text":"Currency Name"},
        {"field": "customer_id", "text": "Customer"},
        {"field": "first_name", "model": TBL_CUSTOMER, "label":"customer_name", "text":"Customer Name"},
        {"field": "branch_id", "text": "Branch"},
        {"field": "name", "model": TBL_BRANCH, "label": "branch_name", "text": "Branch Name"},
        {"field": "chart_of_account", "text": "Chart Of Account"},
        {"field": "account_title", "model": TBL_CHART_OF_ACCOUNT, "label":"chart_of_account_name", "text":"Chart Of Account Name"},
        {"field": "balance", "text": "Balance"},
        {"field": "available_bal", "text": "Available Balance"},
        {"field": "blocked_bal", "text": "Blocked Balance"},
        {"field": "account_status", "text": "Account Status"},
        {"field": "closing_date", "text": "Closing Date"},
        {"field": "block", "text": "Block"},
        {"field": "block_reason", "text": "Block Reason"},
        {"field": "last_tran_date", "text": "Last Tran Date"},
        {"field": "allow_negative", "text": "Allow Negative"},
    ]
    
  def get_list_query(self, model):
        return db.query(model).\
            outerjoin(TBL_BRANCH, TBL_BRANCH.id==model.branch_id).\
            outerjoin(TBL_CURRENCY, TBL_CURRENCY.id==model.currency).\
            outerjoin(TBL_CUSTOMER, TBL_CUSTOMER.id==model.customer_id).\
            outerjoin(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id==model.chart_of_account)

    
  def before_save(self):
    Errors = {}
    apObj = db.query(TBL_ACCOUNT_PRODUCT).\
      filter(TBL_ACCOUNT_PRODUCT.account_product_type=='Vault').\
      filter(TBL_ACCOUNT_PRODUCT.currency==self.item['currency']).\
      first()
    if apObj:
      coaObj = db.query(TBL_CHART_OF_ACCOUNT).filter(TBL_CHART_OF_ACCOUNT.id==apObj.chart_of_account).first()
      self.item.update({
        'product': apObj.id,
        'chart_of_account': apObj.chart_of_account,
        'balance_side': coaObj.balance_side,
        'account_status': 'Open',
        'type': 'Vault',
        'allow_negative': 'N',
        'allowed_trans': 'A',
        'open_date': datetime.now().strftime('%Y-%m-%d'),
      })
      
    else:
      Errors['currency'] = core_lib.getLang('cannot_find_account_product_for_selected_currency', {}, lang=self.lang)
      
    if Errors:
      return False, Errors
    
    return True, ''
  
  def before_update(self):
    aeObj = db.query(TBL_ACCOUNT_ENTRY).filter(TBL_ACCOUNT_ENTRY.account_id==self.id).first()
      
    if aeObj:
      obj = db.query(TBL_ACCOUNT).filter(TBL_ACCOUNT.id==self.id).first()
      if obj.currency != self.item['currency'] or obj.branch_id != self.item['branch_id']:
        return False, {'currency': core_lib.getLang('cannot_change_currency_or_branch_for_this_account', {}, lang=self.lang)}
    
    return True, ''
      
  def before_delete(self):
    aeObj = db.query(TBL_ACCOUNT_ENTRY).filter(TBL_ACCOUNT_ENTRY.account_id==self.id).first()
      
    if aeObj:
      return False, {'id': core_lib.getLang('account_has_transaction_cannot_delete', {}, lang=self.lang)}
      
    return True, ''

crud = VAULT_CRUDAPI('Vault','vault', TBL_ACCOUNT,{},schema=VaultSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Vault'])



class TILL_CRUDAPI(CRUDAPI):
  filters = [{"field": "type", "operation": "==", "value": "Till"}]
  def get_header(self):
    return [
        {"field": "id", "text": "ID"},
        {"field": "account_name", "text": "Account Name"},
        {"field": "currency", "text": "Currency"},
        {"field": "description", "model": TBL_CURRENCY, "label":"currency_name", "text":"Currency Name"},
        {"field": "customer_id", "text": "Customer"},
        {"field": "first_name", "model": TBL_CUSTOMER, "label":"customer_name", "text":"Customer Name"},
        {"field": "branch_id", "text": "Branch"},
        {"field": "name", "model": TBL_BRANCH, "label": "branch_name", "text": "Branch Name"},
        {"field": "chart_of_account", "text": "Chart Of Account"},
        {"field": "account_title", "model": TBL_CHART_OF_ACCOUNT, "label":"chart_of_account_name", "text":"Chart Of Account Name"},
        {"field": "balance", "text": "Balance"},
        {"field": "available_bal", "text": "Available Balance"},
        {"field": "blocked_bal", "text": "Blocked Balance"},
        {"field": "account_status", "text": "Account Status"},
        {"field": "closing_date", "text": "Closing Date"},
        {"field": "block", "text": "Block"},
        {"field": "block_reason", "text": "Block Reason"},
        {"field": "last_tran_date", "text": "Last Tran Date"},
        {"field": "allow_negative", "text": "Allow Negative"},
    ]
    
  def get_list_query(self, model):
        return db.query(model).\
            outerjoin(TBL_BRANCH, TBL_BRANCH.id==model.branch_id).\
            outerjoin(TBL_CURRENCY, TBL_CURRENCY.id==model.currency).\
            outerjoin(TBL_CUSTOMER, TBL_CUSTOMER.id==model.customer_id).\
            outerjoin(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id==model.chart_of_account)
  
    
  def before_save(self):
    Errors = {}
    apObj = db.query(TBL_ACCOUNT_PRODUCT).\
      filter(TBL_ACCOUNT_PRODUCT.account_product_type=='Till').\
      filter(TBL_ACCOUNT_PRODUCT.currency==self.item['currency']).\
      first()
      
    if apObj:
      coaObj = db.query(TBL_CHART_OF_ACCOUNT).filter(TBL_CHART_OF_ACCOUNT.id==apObj.chart_of_account).first()
      self.item.update({
        'product': apObj.id,
        'chart_of_account': apObj.chart_of_account,
        'balance_side': coaObj.balance_side,
        'account_status': 'Open',
        'type': 'Till',
        'allow_negative': 'N',
        'allowed_trans': 'A',
        'open_date': datetime.now().strftime('%Y-%m-%d'),
      })
      
    else:
      Errors['currency'] = core_lib.getLang('cannot_find_account_product_for_selected_currency', {}, lang=self.lang)
      
    if Errors:
     
      return False, Errors
    
    return True, ''
  
  def before_update(self):
    aeObj = db.query(TBL_ACCOUNT_ENTRY).filter(TBL_ACCOUNT_ENTRY.account_id==self.id).first()
      
    if aeObj:
      obj = db.query(TBL_ACCOUNT).filter(TBL_ACCOUNT.id==self.id).first()
      if obj.currency != self.item['currency'] or obj.branch_id != self.item['branch_id']:
        return False, {'currency': core_lib.getLang('cannot_change_currency_or_branch_for_this_account', {}, lang=self.lang)}
        
    return True, ''
      
  def before_delete(self):
    aeObj = db.query(TBL_ACCOUNT_ENTRY).filter(TBL_ACCOUNT_ENTRY.account_id==self.id).first()
      
    if aeObj:
      
      return False, {'id': core_lib.getLang('account_has_transaction_cannot_delete', {}, lang=self.lang)}
      
    return True, ''

crud = TILL_CRUDAPI('Till','till', TBL_ACCOUNT,{},schema=TillSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Till'])


class WALLET_CRUDAPI(CRUDAPI):
  filters = [{"field": "type", "operation": "==", "value": "Wallet"}]
  def get_header(self):
    return [
        {"field": "id", "text": "ID"},
        {"field": "account_name", "text": "Account Name"},
        {"field": "currency", "text": "Currency"},
        {"field": "description", "model": TBL_CURRENCY, "label":"currency_name", "text":"Currency Name"},
        {"field": "customer_id", "text": "Customer"},
        {"field": "first_name", "model": TBL_CUSTOMER, "label":"customer_name", "text":"Customer Name"},
        {"field": "branch_id", "text": "Branch"},
        {"field": "name", "model": TBL_BRANCH, "label": "branch_name", "text": "Branch Name"},
        {"field": "chart_of_account", "text": "Chart Of Account"},
        {"field": "account_title", "model": TBL_CHART_OF_ACCOUNT, "label":"chart_of_account_name", "text":"Chart Of Account Name"},
        {"field": "balance", "text": "Balance"},
        {"field": "available_bal", "text": "Available Balance"},
        {"field": "blocked_bal", "text": "Blocked Balance"},
        {"field": "account_status", "text": "Account Status"},
        {"field": "closing_date", "text": "Closing Date"},
        {"field": "block", "text": "Block"},
        {"field": "block_reason", "text": "Block Reason"},
        {"field": "last_tran_date", "text": "Last Tran Date"},
        {"field": "allow_negative", "text": "Allow Negative"},
    ]
    
  def get_list_query(self, model):
        return db.query(model).\
            outerjoin(TBL_BRANCH, TBL_BRANCH.id==model.branch_id).\
            outerjoin(TBL_CURRENCY, TBL_CURRENCY.id==model.currency).\
            outerjoin(TBL_CUSTOMER, TBL_CUSTOMER.id==model.customer_id).\
            outerjoin(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id==model.chart_of_account)
  
    
  def before_save(self):
    Errors = {}
    apObj = db.query(TBL_ACCOUNT_PRODUCT).\
      filter(TBL_ACCOUNT_PRODUCT.account_product_type=='Wallet').\
      filter(TBL_ACCOUNT_PRODUCT.currency==self.item['currency']).\
      first()
      
    if apObj:
      coaObj = db.query(TBL_CHART_OF_ACCOUNT).filter(TBL_CHART_OF_ACCOUNT.id==apObj.chart_of_account).first()
      self.item.update({
        'product': apObj.id,
        'chart_of_account': apObj.chart_of_account,
        'balance_side': coaObj.balance_side,
        'account_status': 'Open',
        'type': 'Wallet',
        'allow_negative': 'N',
        'allowed_trans': 'A',
        'open_date': datetime.now().strftime('%Y-%m-%d'),
      })
      
    else:
      Errors['currency'] = core_lib.getLang('cannot_find_account_product_for_selected_currency', {}, lang=self.lang)
      
    if Errors:
      return False, Errors
      
    
    return True, ''
  
  def before_update(self):
    aeObj = db.query(TBL_ACCOUNT_ENTRY).filter(TBL_ACCOUNT_ENTRY.account_id==self.id).first()
      
    if aeObj:
      obj = db.query(TBL_ACCOUNT).filter(TBL_ACCOUNT.id==self.id).first()
      if obj.currency != self.item['currency'] or obj.branch_id != self.item['branch_id']:
        
        return False, {'currency': core_lib.getLang('cannot_change_currency_or_branch_for_this_account', {}, lang=self.lang)}
  
    return True, ''
  
  def before_delete(self):
    aeObj = db.query(TBL_ACCOUNT_ENTRY).filter(TBL_ACCOUNT_ENTRY.account_id==self.id).first()
      
    if aeObj:
      
      return False, {'id': core_lib.getLang('account_has_transaction_cannot_delete', {}, lang=self.lang)}
      
    return True, ''

crud = WALLET_CRUDAPI('Wallet','wallet', TBL_ACCOUNT,{},schema=WalletSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['wallet'])


class DRAWDOWN_CRUDAPI(CRUDAPI):
  filters = [{"field": "type", "operation": "==", "value": "DrawDown"}]
  def get_header(self):
    return [
        {"field": "id", "text": "ID"},
        {"field": "account_name", "text": "Account Name"},
        {"field": "currency", "text": "Currency"},
        {"field": "description", "model": TBL_CURRENCY, "label":"currency_name", "text":"Currency Name"},
        {"field": "customer_id", "text": "Customer"},
        {"field": "first_name", "model": TBL_CUSTOMER, "label":"customer_name", "text":"Customer Name"},
        {"field": "branch_id", "text": "Branch"},
        {"field": "name", "model": TBL_BRANCH, "label": "branch_name", "text": "Branch Name"},
        {"field": "chart_of_account", "text": "Chart Of Account"},
        {"field": "account_title", "model": TBL_CHART_OF_ACCOUNT, "label":"chart_of_account_name", "text":"Chart Of Account Name"},
        {"field": "balance", "text": "Balance"},
        {"field": "available_bal", "text": "Available Balance"},
        {"field": "blocked_bal", "text": "Blocked Balance"},
        {"field": "account_status", "text": "Account Status"},
        {"field": "closing_date", "text": "Closing Date"},
        {"field": "block", "text": "Block"},
        {"field": "block_reason", "text": "Block Reason"},
        {"field": "last_tran_date", "text": "Last Tran Date"},
        {"field": "allow_negative", "text": "Allow Negative"},
    ]
    
  def get_list_query(self, model):
        return db.query(model).\
            outerjoin(TBL_BRANCH, TBL_BRANCH.id==model.branch_id).\
            outerjoin(TBL_CURRENCY, TBL_CURRENCY.id==model.currency).\
            outerjoin(TBL_CUSTOMER, TBL_CUSTOMER.id==model.customer_id).\
            outerjoin(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id==model.chart_of_account)
  
    
  def before_save(self):
    Errors = {}
    apObj = db.query(TBL_ACCOUNT_PRODUCT).\
      filter(TBL_ACCOUNT_PRODUCT.account_product_type=='DrawDown').\
      filter(TBL_ACCOUNT_PRODUCT.currency==self.item['currency']).\
      first()
    print(self.item,apObj)
    if apObj:
      coaObj = db.query(TBL_CHART_OF_ACCOUNT).filter(TBL_CHART_OF_ACCOUNT.id==apObj.chart_of_account).first()
      self.item.update({
        'product': apObj.id,
        'chart_of_account': apObj.chart_of_account,
        'balance_side': coaObj.balance_side,
        'account_status': 'Open',
        'type': 'DrawDown',
        'allow_negative': 'N',
        'allowed_trans': 'A',
        'open_date': datetime.now().strftime('%Y-%m-%d'),
      })
      
    else:
      Errors['currency'] = core_lib.getLang('cannot_find_account_product_for_selected_currency', {}, lang=self.lang)
      
    if Errors:
      
      return False, Errors
    
    return True, ''
  
  def before_update(self):
    aeObj = db.query(TBL_ACCOUNT_ENTRY).filter(TBL_ACCOUNT_ENTRY.account_id==self.id).first()
      
    if aeObj:
      obj = db.query(TBL_ACCOUNT).filter(TBL_ACCOUNT.id==self.id).first()
      if obj.currency != self.item['currency'] or obj.branch_id != self.item['branch_id']:
        return False, {'currency': core_lib.getLang('cannot_change_currency_or_branch_for_this_account', {}, lang=self.lang)}
        
    return True, ''
  
  def before_delete(self):
    aeObj = db.query(TBL_ACCOUNT_ENTRY).filter(TBL_ACCOUNT_ENTRY.account_id==self.id).first()
      
    if aeObj:
      return False, {'id': core_lib.getLang('account_has_transaction_cannot_delete', {}, lang=self.lang)}
      
    return True, ''
      

crud = DRAWDOWN_CRUDAPI('DrawDown','draw-down', TBL_ACCOUNT,{},schema=DrawDownSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Draw Down'])


class BANK_ACCOUNT_CRUDAPI(CRUDAPI):
  filters = [{"field": "type", "operation": "==", "value": "Bank"}]
  def get_header(self):
    return [
        {"field": "id", "text": "ID"},
        {"field": "account_name", "text": "Account Name"},
        {"field": "bank_name", "text": "Bank Name"},
        {"field": "currency", "text": "Currency"},
        {"field": "description", "model": TBL_CURRENCY, "label":"currency_name", "text":"Currency Name"},
        {"field": "customer_id", "text": "Customer"},
        {"field": "first_name", "model": TBL_CUSTOMER, "label":"customer_name", "text":"Customer Name"},
        {"field": "branch_id", "text": "Branch"},
        {"field": "name", "model": TBL_BRANCH, "label": "branch_name", "text": "Branch Name"},
        {"field": "chart_of_account", "text": "Chart Of Account"},
        {"field": "account_title", "model": TBL_CHART_OF_ACCOUNT, "label":"chart_of_account_name", "text":"Chart Of Account Name"},
        {"field": "balance", "text": "Balance"},
        {"field": "available_bal", "text": "Available Balance"},
        {"field": "blocked_bal", "text": "Blocked Balance"},
        {"field": "account_status", "text": "Account Status"},
        {"field": "closing_date", "text": "Closing Date"},
        {"field": "block", "text": "Block"},
        {"field": "block_reason", "text": "Block Reason"},
        {"field": "last_tran_date", "text": "Last Tran Date"},
        {"field": "allow_negative", "text": "Allow Negative"},
    ]
    
  def get_list_query(self, model):
        return db.query(model).\
            outerjoin(TBL_BRANCH, TBL_BRANCH.id==model.branch_id).\
            outerjoin(TBL_CURRENCY, TBL_CURRENCY.id==model.currency).\
            outerjoin(TBL_CUSTOMER, TBL_CUSTOMER.id==model.customer_id).\
            outerjoin(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id==model.chart_of_account)
  
    
  def before_save(self):
    Errors = {}
    apObj = db.query(TBL_ACCOUNT_PRODUCT).\
      filter(TBL_ACCOUNT_PRODUCT.account_product_type=='Bank').\
      filter(TBL_ACCOUNT_PRODUCT.currency==self.item['currency']).\
      first()
    print(self.item,apObj)
    if apObj:
      coaObj = db.query(TBL_CHART_OF_ACCOUNT).filter(TBL_CHART_OF_ACCOUNT.id==apObj.chart_of_account).first()
      self.item.update({
        'product': apObj.id,
        'chart_of_account': apObj.chart_of_account,
        'balance_side': coaObj.balance_side,
        'account_status': 'Open',
        'type': 'Bank',
        'allow_negative': 'N',
        'allowed_trans': 'A',
        'open_date': datetime.now().strftime('%Y-%m-%d'),
      })
      
    else:
      Errors['currency'] = core_lib.getLang('cannot_find_account_product_for_selected_currency', {}, lang=self.lang)
      
    if Errors:
      
      return False, Errors
    
    return True, ''
  
  def before_update(self):
    aeObj = db.query(TBL_ACCOUNT_ENTRY).filter(TBL_ACCOUNT_ENTRY.account_id==self.id).first()
      
    if aeObj:
      obj = db.query(TBL_ACCOUNT).filter(TBL_ACCOUNT.id==self.id).first()
      if obj.currency != self.item['currency'] or obj.branch_id != self.item['branch_id']:
        return False, {'currency': core_lib.getLang('cannot_change_currency_or_branch_for_this_account', {}, lang=self.lang)}
        
    return True, ''
  
  def before_delete(self):
    aeObj = db.query(TBL_ACCOUNT_ENTRY).filter(TBL_ACCOUNT_ENTRY.account_id==self.id).first()
      
    if aeObj:
      return False, {'id': core_lib.getLang('account_has_transaction_cannot_delete', {}, lang=self.lang)}
      
      
    return True, ''

crud = BANK_ACCOUNT_CRUDAPI('BankAccount','bank-account', TBL_ACCOUNT,{},schema=BankAccountSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Bank Account'])



class E_WALLET_CRUDAPI(CRUDAPI):
  filters = [{"field": "type", "operation": "==", "value": "EWallet"}]
  def get_header(self):
    return [
        {"field": "id", "text": "ID"},
        {"field": "account_name", "text": "Account Name"},
        {"field": "currency", "text": "Currency"},
        {"field": "description", "model": TBL_CURRENCY, "label":"currency_name", "text":"Currency Name"},
        {"field": "customer_id", "text": "Customer"},
        {"field": "first_name", "model": TBL_CUSTOMER, "label":"customer_name", "text":"Customer Name"},
        {"field": "branch_id", "text": "Branch"},
        {"field": "name", "model": TBL_BRANCH, "label": "branch_name", "text": "Branch Name"},
        {"field": "chart_of_account", "text": "Chart Of Account"},
        {"field": "account_title", "model": TBL_CHART_OF_ACCOUNT, "label":"chart_of_account_name", "text":"Chart Of Account Name"},
        {"field": "balance", "text": "Balance"},
        {"field": "available_bal", "text": "Available Balance"},
        {"field": "blocked_bal", "text": "Blocked Balance"},
        {"field": "account_status", "text": "Account Status"},
        {"field": "closing_date", "text": "Closing Date"},
        {"field": "block", "text": "Block"},
        {"field": "block_reason", "text": "Block Reason"},
        {"field": "last_tran_date", "text": "Last Tran Date"},
        {"field": "allow_negative", "text": "Allow Negative"},
    ]
    
  def get_list_query(self, model):
        return db.query(model).\
            outerjoin(TBL_BRANCH, TBL_BRANCH.id==model.branch_id).\
            outerjoin(TBL_CURRENCY, TBL_CURRENCY.id==model.currency).\
            outerjoin(TBL_CUSTOMER, TBL_CUSTOMER.id==model.customer_id).\
            outerjoin(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id==model.chart_of_account)
    
  def before_save(self):
    Errors = {}
    apObj = db.query(TBL_ACCOUNT_PRODUCT).\
      filter(TBL_ACCOUNT_PRODUCT.account_product_type=='EWallet').\
      filter(TBL_ACCOUNT_PRODUCT.currency==self.item['currency']).\
      first()
      
    if apObj:
      coaObj = db.query(TBL_CHART_OF_ACCOUNT).filter(TBL_CHART_OF_ACCOUNT.id==apObj.chart_of_account).first()
      self.item.update({
        'product': apObj.id,
        'chart_of_account': apObj.chart_of_account,
        'balance_side': coaObj.balance_side,
        'account_status': 'Open',
        'type': 'Wallet',
        'allow_negative': 'N',
        'allowed_trans': 'A',
        'open_date': datetime.now().strftime('%Y-%m-%d'),
      })
      
    else:
      Errors['currency'] = core_lib.getLang('cannot_find_account_product_for_selected_currency', {}, lang=self.lang)
      
    if Errors:
      
      return False, Errors
    
    return True, ''
  
  def before_update(self):
    aeObj = db.query(TBL_ACCOUNT_ENTRY).filter(TBL_ACCOUNT_ENTRY.account_id==self.id).first()
      
    if aeObj:
      obj = db.query(TBL_ACCOUNT).filter(TBL_ACCOUNT.id==self.id).first()
      if obj.currency != self.item['currency'] or obj.branch_id != self.item['branch_id']:
        
        return False, {'currency': core_lib.getLang('cannot_change_currency_or_branch_for_this_account', {}, lang=self.lang)}
  
    return True, ''
  
  def before_delete(self):
    aeObj = db.query(TBL_ACCOUNT_ENTRY).filter(TBL_ACCOUNT_ENTRY.account_id==self.id).first()
      
    if aeObj:
      
      return False, {'id': core_lib.getLang('account_has_transaction_cannot_delete', {}, lang=self.lang)}
      
    return True, ''

crud = E_WALLET_CRUDAPI('EWallet','e-wallet', TBL_ACCOUNT,{},schema=EWalletSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['E-Wallet'])


class CUSTOM_CRUDAPI(CRUDAPI):  

  def get_header(self):
    return [
        {"field": "id", "text": "ID"},
        {"field": "customer_id", "text": "Customer"},
        {"field": "first_name", "model": TBL_CUSTOMER, "label":"customer_name", "text":"Customer Name"},
        {"field" : "account_name", "text" : "Account Name"},
        {"field": "branch_id", "text": "Branch"},
        {"field": "name", "model": TBL_BRANCH, "label": "branch_name", "text": "Branch Name"},
        {"field" : "bank_name", "text" : "Bank Name"},
        {"field": "chart_of_account", "text": "Chart Of Account"},
        {"field": "account_title", "model": TBL_CHART_OF_ACCOUNT, "label":"chart_of_account_name" ,"text":"Chart Of Account Name"},
        {"field" : "balance_side", "text" : "Balance Side"},
        {"field" : "currency", "text" : "Currency"},
        {"field": "description", "model": TBL_CURRENCY, "label":"currency_name" , "text":"Currency Name"},
        {"field" : "join_account", "text" : "Join Account"},
        {"field" : "interest_rate", "text" : "Interest Rate"},
        {"field" : "fixed_rate", "text" : "Fixed Rate"},
        {"field" : "charge", "text" : "Charge"},
        {"field" : "open_date", "text" : "Open Date"},
        {"field" : "accrue_interest", "text" : "Accrue Interest"},
        {"field" : "accrue_cur_month", "text" : "Accrue Interest Current Month"},
        {"field" : "accrue_int_book", "text" : "Accrue Interest Booked"},
        {"field" : "accrue_cur_capital", "text" : "Accrue Interest Current Capital"},
        {"field" : "next_accrue_date", "text" : "Next Accrue Date"},
        {"field" : "product", "text" : "Product"},
        {"field": "name", "model": TBL_ACCOUNT_PRODUCT, "label":"product_name" , "text":"Product Name"},
        {"field" : "balance", "text" : "Balance"},
        {"field" : "available_bal", "text" : "Available Bal"},
        {"field" : "blocked_bal", "text" : "Blocked Balance"},
        {"field" : "account_status", "text" : "Account Status"},
        {"field" : "closing_date", "text" : "Closing Date"},
        {"field" : "block", "text" : "Block"},
        {"field" : "block_reason", "text" : "Block Reason"},
        {"field" : "last_tran_date", "text" : "Last Tran Date"},
        {"field" : "dormant", "text" : "Dormant"},
        {"field" : "officer_id", "text" : "Officer ID"},
        {"field" : "tax", "text" : "Tax"},
        {"field" : "maturity_date", "text" : "Maturity Date"},
        {"field" : "limited_amount", "text" : "Limited Amount"},
        {"field" : "type", "text" : "Type"},
        {"field" : "allow_negative", "text" : "Allow Negative"},
        {"field" : "allowed_trans", "text" : "Allowed Trans"},
    ]
  
  def get_list_query(self, model):
      return db.query(model).\
          outerjoin(TBL_BRANCH, TBL_BRANCH.id==model.branch_id).\
          outerjoin(TBL_CURRENCY, TBL_CURRENCY.id==model.currency).\
          outerjoin(TBL_CUSTOMER, TBL_CUSTOMER.id==model.customer_id).\
          outerjoin(TBL_ACCOUNT_PRODUCT, TBL_ACCOUNT_PRODUCT.id==model.product).\
          outerjoin(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id==model.chart_of_account)


  def before_save(self):
    Errors = {}
  
    apObj = db.query(TBL_ACCOUNT_PRODUCT).\
      filter(TBL_ACCOUNT_PRODUCT.id==self.item['product']).\
      filter(TBL_ACCOUNT_PRODUCT.currency==self.item['currency']).\
      first()
      
    if apObj:
      coaObj = db.query(TBL_CHART_OF_ACCOUNT).filter(TBL_CHART_OF_ACCOUNT.id==apObj.chart_of_account).first()
      self.item.update({
        'product': apObj.id,
        'chart_of_account': apObj.chart_of_account,
        'balance_side': coaObj.balance_side,
        'account_status': 'Open',
        'type': apObj.account_product_type,
        'allow_negative': 'N',
        'allowed_trans': 'A',
        'open_date': datetime.now().strftime('%Y-%m-%d'),
      })
      
    else:
      Errors['currency'] = core_lib.getLang('cannot_find_account_product_for_selected_currency', {}, lang=self.lang)
      
    if Errors:
      
      return False, Errors
    
    return True, ''
  
  def before_update(self):
    aeObj = db.query(TBL_ACCOUNT_ENTRY).filter(TBL_ACCOUNT_ENTRY.account_id==self.id).first()
      
    if aeObj:
      obj = db.query(TBL_ACCOUNT).filter(TBL_ACCOUNT.id==self.id).first()
      if obj.currency != self.item['currency'] or obj.branch_id != self.item['branch_id']:
        return False, {'currency': core_lib.getLang('cannot_change_currency_or_branch_for_this_account', {}, lang=self.lang)}
        
    return True, ''
  
  def before_delete(self):
    aeObj = db.query(TBL_ACCOUNT_ENTRY).filter(TBL_ACCOUNT_ENTRY.account_id==self.id).first()
      
    if aeObj:
      return False, {'id': core_lib.getLang('account_has_transaction_cannot_delete', {}, lang=self.lang)}
      
      
    return True, ''
  
crud = CUSTOM_CRUDAPI('AccountCreation', 'account-creation', TBL_ACCOUNT, {}, schema=AccountCreationSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Account Creation'])
