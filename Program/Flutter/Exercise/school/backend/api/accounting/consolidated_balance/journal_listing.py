from api.accounting.account.models import TBL_ACCOUNT
from api.accounting.chart_of_account.models import TBL_CHART_OF_ACCOUNT
from api.accounting.transaction.models import TBL_TRANSACTION
from api.branch.models import TBL_BRANCH
from api.currency.models import TBL_CURRENCY
from api.product.models import TBL_PRODUCT
from lib.excel_generator import ExcelGenerator
from lib.render_api import response_msg
from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *
import lib.helper as helper
from api.customer.models import TBL_CUSTOMER
from api.supplier.models import TBL_SUPPLIER

# Custom route for import file
@app.get("/api/v1/wb/journal-listing", tags=['Journal Listing'])
async def view_journal_listing(
    branches: str = None,
    chart_of_account: str = None,
    operation_id: str = None,
    reference: str = None,
    transaction_date: str = None,
    account_id: str = None,
    module_type: str = None,
    customer_id: str = None,
    supplier_id: str = None,
    product_id: str = None,
    rounding: bool = False,
    size: int = 10,
    page: int = 1,
    lang: str = None,
    current_user: User = Depends(get_current_active_user),
):
    try:
        lang = lang if lang else current_user.language
        # User permission
        if not core_lib.check_role_permission(current_user.id, 'JournalListing', 'VL'):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=core_lib.getLang('permission_denied', lang=lang)
            )
            
        obj    = get_journal_data(current_user, branches, chart_of_account, operation_id, reference, transaction_date, account_id, module_type, rounding, size, page, customer_id, supplier_id, product_id)
        total  = obj.count()
        obj    = obj.limit(size).offset((page - 1) * size)
        t_page = math.ceil(total / size)
      
        return response_msg(
            title='Journal Listing', 
            msg='Data retrieved successful', 
            code=200, 
            status=True, 
            error={}, 
            data={
                'lists': jsonable_encoder( obj.all()),
                'total': total,
                'total_page': t_page,
                'current_page': page,
                'size': size,
            }
        )
            
    except Exception as e:
        db.rollback()
        logger.error(e)
        raise e
    
    finally:
        db.close()
        
 
def get_journal_data(current_user, branches, chart_of_account, operation_id, reference, transaction_date, account_id, module_type, rounding, size, page, customer_id=None, supplier_id=None, product_id=None):
    if not branches:
        branches = [current_user.working_branch]
    else:
        branches = branches.split(',')
    
    Format	= 'FM9,999,999,990.00' if rounding else 'FM9,999,990.000000000'
    access_branches = current_user.access_branches.split(',')
    accessible_branch = [x for x in branches if x in access_branches]
    
    obj = db.query(
        TBL_JOURNAL.id,
        TBL_JOURNAL.transaction_date,
        TBL_JOURNAL.debit_credit,
        TBL_JOURNAL.chart_of_account,
        TBL_CHART_OF_ACCOUNT.account_title,
        TBL_JOURNAL.transaction_code,
        TBL_TRANSACTION.description,
        TBL_JOURNAL.currency,
        func.to_char(TBL_JOURNAL.amount, Format).label('amount'),
        func.to_char(TBL_JOURNAL.lcy_amount, Format).label('lcy_amount'),
        TBL_JOURNAL.reference,
        TBL_JOURNAL.note,
        TBL_JOURNAL.account_id,
        TBL_ACCOUNT.account_name,
        TBL_JOURNAL.system_date,
        TBL_JOURNAL.branch_id,
        TBL_BRANCH.name,
        TBL_JOURNAL.operation_id,
        TBL_JOURNAL.product_id,
        TBL_PRODUCT.name.label('product_name'),
        TBL_JOURNAL.invoice_id,
        TBL_JOURNAL.module_type,
        TBL_JOURNAL.re_created_by,
        TBL_JOURNAL.re_created_at,
        TBL_JOURNAL.customer_id,
        (TBL_CUSTOMER.last_name + ' ' + TBL_CUSTOMER.first_name).label('customer_name'),
        TBL_JOURNAL.supplier_id,
        (TBL_SUPPLIER.last_name + ' ' + TBL_SUPPLIER.first_name).label('supplier_name'),
    ).\
    outerjoin(TBL_BRANCH, TBL_BRANCH.id==TBL_JOURNAL.branch_id).\
    outerjoin(TBL_CURRENCY, TBL_CURRENCY.id==TBL_JOURNAL.currency).\
    outerjoin(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id==TBL_JOURNAL.chart_of_account).\
    outerjoin(TBL_TRANSACTION, TBL_TRANSACTION.id==TBL_JOURNAL.transaction_code).\
    outerjoin(TBL_ACCOUNT, TBL_ACCOUNT.id==TBL_JOURNAL.account_id).\
    outerjoin(TBL_PRODUCT, TBL_PRODUCT.id==TBL_JOURNAL.product_id).\
    outerjoin(TBL_CUSTOMER, TBL_CUSTOMER.id==TBL_JOURNAL.customer_id).\
    outerjoin(TBL_SUPPLIER, TBL_SUPPLIER.id==TBL_JOURNAL.supplier_id).\
    filter(TBL_JOURNAL.branch_id.in_(accessible_branch)).\
    order_by(TBL_JOURNAL.id.asc())
    
    if customer_id:
        obj = obj.filter(TBL_JOURNAL.customer_id.in_(customer_id.split(',')))
        
    if supplier_id:
        obj = obj.filter(TBL_JOURNAL.supplier_id.in_(supplier_id.split(',')))
        
    if product_id:
        obj = obj.filter(TBL_JOURNAL.product_id.in_(product_id.split(',')))
        
    if chart_of_account:
        obj = obj.filter(TBL_JOURNAL.chart_of_account.in_(chart_of_account.split(',')))
        
    if operation_id:
        obj = obj.filter(TBL_JOURNAL.operation_id.in_(operation_id.split(',')))
        
    if reference:
        obj = obj.filter(TBL_JOURNAL.reference.in_(reference.split(',')))
        
    if account_id:
        obj = obj.filter(TBL_JOURNAL.account_id.in_(account_id.split(',')))
        
    if module_type:
        obj = obj.filter(TBL_JOURNAL.module_type.in_(module_type.split(',')))
    
    if not chart_of_account and not operation_id and not reference and not account_id and not module_type and not transaction_date:
        transaction_date = str(helper.loadSystemDate(db))
            
    if transaction_date:
        tran_date = str(transaction_date).split(',')
        if len(tran_date) == 2:
            obj = obj.filter(TBL_JOURNAL.transaction_date.between(tran_date[0], tran_date[1]))
        else:
            obj = obj.filter(TBL_JOURNAL.transaction_date.in_(tran_date))
        
    return obj  
        
@app.get("/api/v1/wb/journal-listing/download_excel/", tags=['Journal Listing'])
async def download_journal_listing(
    branches: str = None,
    chart_of_account: str = None,
    operation_id: str = None,
    reference: str = None,
    transaction_date: str = None,
    account_id: str = None,
    module_type: str = None,
    customer_id: str = None,
    supplier_id: str = None,
    product_id: str = None,
    rounding: bool = True,
    size: int = 10,
    page: int = 1,
    lang: str = None,
    current_user: User = Depends(get_current_active_user),
):
    
    lang = lang if lang else current_user.language
    # User permission
    if not core_lib.check_role_permission(current_user.id, 'JournalListing', 'VL'):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=core_lib.getLang('permission_denied', lang=lang)
        )
        
    obj = get_journal_data(current_user, branches, chart_of_account, operation_id, reference, transaction_date, account_id, module_type, rounding, size, page, customer_id, supplier_id, product_id)
    obj = obj.all()
    excel_gen = ExcelGenerator("journal_listing.xlsx")

    # Add multiple sheets
    excel_gen.add_sheet("Journal Listing")

    # Set headers for "Sales"
    consol_bal_headers = [
        "ID", "Transaction Date", "Debit Credit", "Chart Of Account", "Transaction Code", 
        "Currency", "Amount", "LCY Amount", "Reference", "Invoice ID", "Product ID", "Product Name",
        "Customer ID", "Customer Name", "Supplier ID", "Supplier Name",
        "Account Name", "Operation ID", "Module Type", "Branch", "Re Created By", "Re Created At",
        "System Date", "Note"
    ]
    
    # Add dynamic data to "Inventory" using column mapping
    consol_bal_column_mapping = {
        "id"              : "ID",
        "transaction_date": "Transaction Date",
        "debit_credit"    : "Debit Credit",
        "chart_of_account": "COA",
        "account_title"   : "Chart Of Account",
        "transaction_code": "Transaction Code",
        "description"     : "Transaction Description",
        "currency"        : "Currency",
        "amount"          : "Amount",
        "lcy_amount"      : "LCY Amount",
        "reference"       : "Reference",
        "invoice_id"      : "Invoice ID",
        "product_id"      : "Product ID",
        "product_name"    : "Product Name",
        "customer_id"     : "Customer ID",
        "customer_name"   : "Customer Name",
        "supplier_id"     : "Supplier ID",
        "supplier_name"   : "Supplier Name",
        "account_name"    : "Account Name",
        "operation_id"    : "Operation ID",
        "module_type"     : "Module Type",
        "name"            : "Branch",
        "re_created_by"   : "Re Created By",
        "re_created_at"   : "Re Created At",
        "system_date"      : "System Date",
        "note"            : "Note"
    }
    
    # Set title for the sheet
    excel_gen.set_title("Journal Listing", merge_range="A1:X1", sheet_name='Journal Listing')
    
    # Add headers    
    excel_gen.set_header(consol_bal_headers, sheet_name="Journal Listing")
    excel_gen.add_dynamic_rows(jsonable_encoder(obj), consol_bal_column_mapping, sheet_name="Journal Listing")

    # Or Get Excel file for API response (in-memory)
    excel_file = excel_gen.get_excel_file()

    # Return the Excel file as a streaming response
    return StreamingResponse(
        excel_file,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=journal_listing.xlsx"}
    )