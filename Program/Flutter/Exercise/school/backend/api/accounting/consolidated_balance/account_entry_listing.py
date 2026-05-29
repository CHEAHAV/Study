from api.accounting.account.models import TBL_ACCOUNT
from api.accounting.chart_of_account.models import TBL_CHART_OF_ACCOUNT
from api.accounting.transaction.models import TBL_TRANSACTION
from api.branch.models import TBL_BRANCH
from lib.render_api import response_msg
from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *
import lib.helper as helper
from api.customer.models import TBL_CUSTOMER

# Custom route for import file
@app.get("/api/v1/wb/account-entry-listing", tags=['Account Entry Listing'])
async def view_journal_listing(
    branches: str = None,
    account_id: str = None,
    operation_id: str = None,
    reference: str = None,
    transaction_date: str = None,
    size: int = 10,
    page: int = 1,
    lang: str = None,
    current_user: User = Depends(get_current_active_user),
):
    try:
        lang = lang if lang else current_user.language
        # User permission
        if not core_lib.check_role_permission(current_user.id, 'AccountEntryListing', 'VL'):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=core_lib.getLang('permission_denied', lang=lang)
            )
            
        if not branches:
            branches = [current_user.working_branch]
        else:
            branches = branches.split(',')

        access_branches = current_user.access_branches.split(',')
        accessible_branch = [x for x in branches if x in access_branches]
        
        if not transaction_date:
            transaction_date = str(helper.loadSystemDate(db))
            
        obj = db.query(
            TBL_ACCOUNT_ENTRY.id,
            TBL_ACCOUNT_ENTRY.account_id,
            TBL_ACCOUNT.account_name,
            TBL_ACCOUNT_ENTRY.customer_id,
            TBL_ACCOUNT_ENTRY.chart_of_account,
            TBL_ACCOUNT_ENTRY.currency,
            TBL_ACCOUNT_ENTRY.debit_credit,
            TBL_ACCOUNT_ENTRY.amount,
            TBL_ACCOUNT_ENTRY.note,
            TBL_ACCOUNT_ENTRY.transaction_code,
            TBL_ACCOUNT_ENTRY.transaction_date,
            TBL_ACCOUNT_ENTRY.operation_id,
            TBL_ACCOUNT_ENTRY.reference,
            TBL_ACCOUNT_ENTRY.module_type,
            TBL_ACCOUNT_ENTRY.branch_id,
            TBL_BRANCH.name,
            TBL_ACCOUNT_ENTRY.re_created_by,
            TBL_ACCOUNT_ENTRY.re_created_at
        ).\
        outerjoin(TBL_BRANCH, TBL_BRANCH.id==TBL_ACCOUNT_ENTRY.branch_id).\
        outerjoin(TBL_CUSTOMER, TBL_CUSTOMER.id==TBL_ACCOUNT_ENTRY.customer_id).\
        outerjoin(TBL_TRANSACTION, TBL_TRANSACTION.id==TBL_JOURNAL.transaction_code).\
        outerjoin(TBL_ACCOUNT, TBL_ACCOUNT.id==TBL_JOURNAL.account_id).\
        filter(TBL_ACCOUNT_ENTRY.branch_id.in_(accessible_branch))
         
            
        if operation_id:
            obj = obj.filter(TBL_JOURNAL.operation_id.in_(operation_id.split(',')))
            
        if reference:
            obj = obj.filter(TBL_JOURNAL.reference.in_(reference.split(',')))
            
        if transaction_date:
            obj = obj.filter(TBL_JOURNAL.transaction_date.in_(transaction_date.split(',')))
            
        if account_id:
            obj = obj.filter(TBL_JOURNAL.account_id.in_(account_id.split(',')))
          
        total   = obj.count()
        obj     = obj.limit(size).offset((page-1)*size)  
        t_page = math.ceil(total / size)
      
        return response_msg(
            title='Trial Balance', 
            msg='Data retrieved successful', 
            code=200, 
            status=True, 
            error={}, 
            data={
                'combined': jsonable_encoder( obj.all()),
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