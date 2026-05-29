from decimal import Decimal
from api.accounting.account.models import TBL_ACCOUNT
from api.accounting.account_product.models import TBL_ACCOUNT_PRODUCT
from api.accounting.chart_of_account.models import TBL_CHART_OF_ACCOUNT
from api.accounting.transaction.models import TBL_TRANSACTION
from api.currency.models import TBL_CURRENCY
from main import app
from core.crud_api import *
from .models import *
from .schemas import *
import lib.accounting_tool as at
import lib.acc_validation as av
import lib.currency_lib as cl
from api.product.models import TBL_PRODUCT
from api.customer.models import TBL_CUSTOMER
from api.supplier.models import TBL_SUPPLIER
from api.sale_payment.models import TBL_SALE_PAYMENT

class ADJUSTMENT_CRUD_API(CRUDAPI):
  
  def get_header(self):
    return [
        {"field": "id", "text": "ID"},
        {"field":"currency_id", "text": "Currency"},
        {"field": "description", "model": TBL_CURRENCY, "label": "currency_name", "text": "Currency Name"},
        {"field":"transaction_date", "text": "Transaction Date"},
        {"field":"exchange_rate", "text": "Exchange Rate"},
        {"field":"total_dr_amount", "text": "Total Dr Amount"},
        {"field":"total_cr_amount", "text": "Total Cr Amount"},
        {"field":"note", "text": "Note"},
        {"field":"attachment", "text": "Attachment"},
        {"label": "attachment_link", "concat": [{'field': 'attachment', 'separator': f"{os.getenv('APP_URL','')}/static/images/AdjustmentTool/" }], "text": "Attachment Link"},
    ]
    
  def get_list_query(self, model):
    return db.query(model).outerjoin(TBL_CURRENCY, TBL_CURRENCY.id == model.currency_id)
  
  def get_header_sub(self):
    return {
      'debit_credit': [
        {"field": "id" , "text": "ID"},
        {"field": "debit_credit", "text": "Debit Credit"},
        {"field": "account_id", "text": "Account"},
        {"field": "account_name", "model": TBL_ACCOUNT, "label": "account_name", "text": "Account Name"},
        {"field": "chart_of_account_id", "text": "Chart of Account ID"},
        {"field": "", "concat": [{"field": "chart_of_account_id"},{"field": "account_title", "model": TBL_CHART_OF_ACCOUNT}], "label": "chart_of_account_name", "text": "Chart of Account"},
        {"field": "amount", "text": "Amount"},
        {"field": "exchange_rate", "text": "Exchange Rate"},
        {"field": "lcy_amount", "text": "LCY Amount"},
        {"field": "transaction_code", "text": "Transaction Code"},
        {"field": "description", "model": TBL_TRANSACTION, "label": "transaction_name", "text": "Transaction Name"},
        {"field": "reference", "text": "Reference"},
        {"field": "note", "text": "Note"},
        {"field": "product_id", "text": "Product"},
        {"field": "name", "model": TBL_PRODUCT, "label": "product_name", "text": "Product Name"},
        {"field": "invoice_id", "text": "Invoice ID"},
        {"field": "customer_id", "text": "Customer"},
        {"field": "", "concat": [{"field": "first_name", "model": TBL_CUSTOMER},{"field": "last_name", "model": TBL_CUSTOMER}], "label": "customer_name", "text": "Customer Name"},
        {"field": "supplier_id", "text": "Supplier"},
        {"field": "", "concat": [{"field": "first_name", "model": TBL_SUPPLIER},{"field": "last_name", "model": TBL_SUPPLIER}], "label": "supplier_name", "text": "Supplier Name"},
      ]
    }
    
  def get_vsi_query(self, record_type=''):
    model = getattr(self.moduleList, str(self.sub_models.get('debit_credit').__name__) + record_type)
    obj   = db.query(model).\
            outerjoin(TBL_TRANSACTION, TBL_TRANSACTION.id == model.transaction_code).\
            outerjoin(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id == model.chart_of_account_id). \
            outerjoin(TBL_PRODUCT, TBL_PRODUCT.id == model.product_id).\
            outerjoin(TBL_CUSTOMER, TBL_CUSTOMER.id == model.customer_id).\
            outerjoin(TBL_SUPPLIER, TBL_SUPPLIER.id == model.supplier_id). \
            outerjoin(TBL_ACCOUNT, TBL_ACCOUNT.id == model.account_id)
              
    return { 'debit_credit': obj }
  
  def check_validation(self, ajt_data, dr_cr_data=[]):
    AV     = av.ACC_VALIDATION()
    Errors = {}
    error  = {}
    
    currency = ajt_data.get('currency_id','')
    transaction_date = ajt_data.get('transaction_date','')
    
    count = 0
    for d in dr_cr_data:
      coa         = d.get('chart_of_account_id','')
      amount      = d.get('amount',0)
      product_id  = d.get('product_id','')
      invoice_id  = d.get('invoice_id','')
      customer_id = d.get('customer_id','')
      supplier_id = d.get('supplier_id','')
      
      # Product
      if product_id:
        product = db.query(TBL_PRODUCT).filter(TBL_PRODUCT.id==product_id).first()
        if not product:
          error.update({"%s"%(count): { 'product_id' : 'This product is invalid.'}})
        
      # Invoice
      if invoice_id:
        invoice = db.query(TBL_SALE_PAYMENT).filter(TBL_SALE_PAYMENT.id==invoice_id).first()
        if not invoice:
          error.update({"%s"%(count): { 'invoice_id' : 'This invoice is invalid.'}})
        
      # Customer
      if customer_id:
        customer = db.query(TBL_CUSTOMER).filter(TBL_CUSTOMER.id==customer_id).first()
        if not customer:
          error.update({"%s"%(count): { 'customer_id' : 'This customer is invalid.'}})
        
      # Supplier
      if supplier_id:
        supplier = db.query(TBL_SUPPLIER).filter(TBL_SUPPLIER.id==supplier_id).first()
        if not supplier:
          error.update({"%s"%(count): { 'supplier_id' : 'This supplier is invalid.'}})
      
      # COA that already link to account
      ap_obj 	= db.query(TBL_ACCOUNT_PRODUCT).\
                filter(TBL_ACCOUNT_PRODUCT.chart_of_account==coa).\
                first()
      if ap_obj:
        a_obj = db.query(TBL_ACCOUNT.id, TBL_ACCOUNT.chart_of_account).\
              filter(TBL_ACCOUNT.chart_of_account == coa).\
              first()
                
        if not a_obj:
          error.update({"%s"%(count): { 'chart_of_account_id' :  'This COA required Account'}})
        
      # COA match to selected  
      coa_obj =	db.query(TBL_CHART_OF_ACCOUNT).filter(TBL_CHART_OF_ACCOUNT.id==coa,TBL_CHART_OF_ACCOUNT.currency==currency).first()
      if not coa_obj:
        error.update({"%s"%(count): { 'chart_of_account_id' : 'Currency and chart of account is not match.'}})
        
      # Amount greeter than 0
      if amount <= 0:
        error.update({"%s"%(count): { 'amount' : 'Amount must be greater than 0' }})
        
      # Transaction code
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
    
    total_dr_amount = 0
    total_cr_amount = 0
    
    for d in dr_cr_data:
      if d.get('debit_credit') == 'Dr':
        total_dr_amount += Decimal(d.get('amount', 0))
      else:
        total_cr_amount += Decimal(d.get('amount', 0))
    
    self.item.update({
      'total_dr_amount': total_dr_amount,
      'total_cr_amount': total_cr_amount,
    })
      
    # if cl.formatNumberRound(total_dr_amount) != cl.formatNumberRound(total_cr_amount):
    #   return False, {'total_dr_amount': core_lib.getLang('amount_not_match', {}, lang=self.lang)}
        
          
    cv = self.check_validation(self.item, dr_cr_data=dr_cr_data)
    if not cv[0]:
      return cv
    
    if not self.get_num_of_auth():
      self.postJournal(self.item, dr_cr_data)
   
    return True,''
  
  def after_approve(self):
    obj   = db.query(TBL_ADJUSTMENT_TOOL).filter(TBL_ADJUSTMENT_TOOL.id==self.id).first()
    data  = jsonable_encoder(obj)
    
    dr_cr_obj = db.query(TBL_ADJUSTMENT_TOOL_DETAIL).\
      filter(TBL_ADJUSTMENT_TOOL_DETAIL.parent_id==self.id).\
      all()
      
    dr_cr_data = jsonable_encoder(dr_cr_obj)
    cv         = self.check_validation(data, dr_cr_data=dr_cr_data)
    if not cv[0]:
      return cv
    
    self.postJournal(data, dr_cr_data)
    
    return True,''

  def before_update(self):
    obj = db.query(TBL_ADJUSTMENT_TOOL).filter(TBL_ADJUSTMENT_TOOL.id==self.id).first()
    if obj and obj.re_status == 'AUTH':
      return False, {'id': core_lib.getLang('record_cannot_change', {}, lang=self.lang)}
  
  def before_delete(self):
    obj = db.query(TBL_ADJUSTMENT_TOOL).filter(TBL_ADJUSTMENT_TOOL.id==self.id).first()
    if obj and obj.re_status == 'AUTH':
      return False, {'id': core_lib.getLang('record_cannot_change', {}, lang=self.lang)}

  def postJournal(self, ajt_obj, data):
    try:
      for d in data:
        dt = {
          'currency'        : ajt_obj['currency_id'],
          'debit_credit'    : d.get('debit_credit', ''),
          'chart_of_account': d.get('chart_of_account_id', ''),
          'transaction_date': ajt_obj['transaction_date'],
          'transaction_code': d.get('transaction_code', ''),
          'operation_id'    : self.id,
          'module_type'     : 'AJT',
          'reference'       : d.get('reference', ''),
          'account_id'      : d.get('account_id', ''),
          'note'            : d.get('note', ''),
          'amount'          : d.get('amount', 0),
          'exchange_rate'   : d.get('exchange_rate', 1),
          'branch_id'       : self.current_user.working_branch,
          're_created_by'   : self.current_user.id,
          're_created_at'   : datetime.now(),
          'product_id'      : d.get('product_id', ''),
          'invoice_id'      : d.get('invoice_id', ''),
          'customer_id'     : d.get('customer_id', ''),
          'supplier_id'     : d.get('supplier_id', ''),
          're_version'      : 0,
        }
        
        at.ACCOUNTING_TOOL(db,**dt).postAccounting()
    
    except Exception as e:
      raise e
    
crud = ADJUSTMENT_CRUD_API('AdjustmentTool','adjustment-tool', TBL_ADJUSTMENT_TOOL,{
  'debit_credit':TBL_ADJUSTMENT_TOOL_DETAIL
}, schema=AdjustmentToolSchema, sub_schema=AdjustmentToolListSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Adjustment Tool'])
