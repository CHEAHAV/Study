from api.accounting.account.models import TBL_ACCOUNT
from api.accounting.chart_of_account.models import TBL_CHART_OF_ACCOUNT
from api.accounting.transaction.models import TBL_TRANSACTION
from api.branch.models import TBL_BRANCH
from api.customer.models import TBL_CUSTOMER
from lib.excel_generator import ExcelGenerator
from lib.render_api import response_msg
from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *
import lib.helper as helper
from lib.currency_lib import formatNumberRound

# Custom route for import file


@app.get("/api/v1/wb/search-account-current-branch", tags=['Search Account'])
async def search_account(
    query_string: str,
    size: int = 10,
    page: int = 1,
    lang: str = None,
    current_user: User = Depends(get_current_active_user),
):
    try:
        search			= query_string
        Account			= []
        FilterCondition = []
        CurrentBranch	= current_user.working_branch
        total           = 0
        t_page          = 0
        
        if not search.isspace():
            search = search.strip()
            if not search is None:
                FilterCondition.append(or_(TBL_ACCOUNT.id.ilike('%'+search+'%'),TBL_ACCOUNT.account_name.ilike('%'+search+'%')))

                Acc     = db.query(TBL_ACCOUNT).filter(TBL_ACCOUNT.branch_id==CurrentBranch).filter(*FilterCondition).order_by(TBL_ACCOUNT.id)
                total   = Acc.count()
                Acc     = Acc.limit(size).offset((page-1)*size)
                t_page  = math.ceil(total / size)
                
                for row in Acc:
                    dic = {"id":row.id, "text":"%s - %s" %(row.id,row.account_name)}
                    Account.append(dic)
                    

        return response_msg(
            title='Account List', 
            msg='Data retrieved successful', 
            code=200, 
            status=True, 
            error={}, 
            data={
                'accounts': jsonable_encoder(Account),
                'total': total,
                'total_page': t_page,
                'current_page': page,
                'size': size,
            }
        )
    
    except Exception as e:
        db.rollback()
        logger.error(e)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred during load data: " + str(e)
        )
    finally:
        db.close()

def getAccountBeginningBalance(AObj, FromDate):

    try:
        AccID 			=	AObj.id
        FromDate 	 	=	str(FromDate)
        BeginBalance 	=	0
        AccObj 			=	db.query(TBL_DAILY_ACCOUNT_BALANCE).\
                            filter(TBL_DAILY_ACCOUNT_BALANCE.account_id == AccID).\
                            filter(TBL_DAILY_ACCOUNT_BALANCE.system_date < FromDate).\
                            order_by(TBL_DAILY_ACCOUNT_BALANCE.system_date.desc()).first()
        if AccObj:
            BeginBalance	=	AccObj.amount

        return BeginBalance
    except:
        raise
    
def getAccountEndBalance(AObj, ToDate):

    try:
        AccID      = AObj.id
        BranchId   = AObj.branch_id
        ToDate     = str(ToDate)
        EndBalance = 0
        SystemDate = str(helper.loadSystemDate(db))
        
        if ToDate == SystemDate:
            AccObj = db.query(TBL_ACCOUNT).\
                filter(TBL_ACCOUNT.id == AccID).\
                filter(TBL_ACCOUNT.branch_id == BranchId). \
                first()
            if AccObj:
                EndBalance	=	AccObj.balance
        else:
            AccObj = db.query(TBL_DAILY_ACCOUNT_BALANCE).\
                filter(TBL_DAILY_ACCOUNT_BALANCE.account_id == AccID).\
                filter(TBL_DAILY_ACCOUNT_BALANCE.system_date < ToDate).\
                filter(TBL_DAILY_ACCOUNT_BALANCE.branch_id == BranchId).\
                order_by(TBL_DAILY_ACCOUNT_BALANCE.system_date.desc()).first()
            if AccObj:
                EndBalance	=	AccObj.amount

        return EndBalance
    except:
        raise

@app.get("/api/v1/wb/account-transaction", tags=['Account Transaction'])
async def view_account_transaction(
    account_id: str = None,
    from_date: str = None,
    to_date: str = None,
    size: int = 10,
    page: int = 1,
    lang: str = None,
    current_user: User = Depends(get_current_active_user),
):
    try:
        SystemDate  =	str(helper.loadSystemDate(db))
        FromDate	=	from_date if from_date else SystemDate[:8]+'01'
        ToDate 		=	to_date if to_date else SystemDate
        AccountID	=	account_id 
        AObj 		=	None
        AEObj 		=	None
        BeginningBal =	0
        EndBalance  =	0
        total        =	0
        t_page       =	0
        
        if AccountID:
            AObj         = db.query(TBL_ACCOUNT).filter(TBL_ACCOUNT.id == AccountID).first()
            Operator     = 1 if AObj.balance_side == 'Dr' else -1
            BeginningBal = getAccountBeginningBalance(AObj, FromDate)
            EndBalance   = getAccountEndBalance(AObj, ToDate)
            debit_case   = case([(TBL_ACCOUNT_ENTRY.debit_credit == 'Dr', TBL_ACCOUNT_ENTRY.amount)], else_=0)*Operator
            credit_case  = case([(TBL_ACCOUNT_ENTRY.debit_credit == 'Cr', TBL_ACCOUNT_ENTRY.amount)], else_=0)*Operator
        
            AEObj 	=	db.query(
                            TBL_ACCOUNT_ENTRY.transaction_date,
                            TBL_ACCOUNT_ENTRY.transaction_code,
                            TBL_ACCOUNT_ENTRY.currency,
                            TBL_ACCOUNT_ENTRY.reference,
                            TBL_ACCOUNT_ENTRY.operation_id,
                            TBL_ACCOUNT_ENTRY.amount,
                            TBL_ACCOUNT_ENTRY.debit_credit,
                            TBL_ACCOUNT_ENTRY.customer_id,
                            TBL_TRANSACTION.description,
                            case([(TBL_CUSTOMER.first_name!=None, TBL_CUSTOMER.first_name)], else_='').label('first_name'),
                            case([(TBL_CUSTOMER.last_name!=None, TBL_CUSTOMER.last_name)], else_='').label('last_name'),
                            (TBL_CUSTOMER.id+' '+TBL_CUSTOMER.last_name+' '+TBL_CUSTOMER.first_name).label('customer_name'),
                            case([(TBL_ACCOUNT_ENTRY.debit_credit == AObj.balance_side, TBL_ACCOUNT_ENTRY.amount)], else_=0).label('inflow'),
                            case([(TBL_ACCOUNT_ENTRY.debit_credit != AObj.balance_side, TBL_ACCOUNT_ENTRY.amount)], else_=0).label('outflow'),
                            (func.sum(debit_case - credit_case).over(order_by=[TBL_ACCOUNT_ENTRY.transaction_date, TBL_ACCOUNT_ENTRY.id]) + BeginningBal).label('balance')
                        ).\
                        filter(TBL_ACCOUNT_ENTRY.transaction_date.between(FromDate,ToDate)).\
                        filter(TBL_ACCOUNT_ENTRY.account_id == AccountID).\
                        outerjoin(TBL_TRANSACTION, TBL_TRANSACTION.id == TBL_ACCOUNT_ENTRY.transaction_code).\
                        outerjoin(TBL_CUSTOMER, TBL_CUSTOMER.id == TBL_ACCOUNT_ENTRY.customer_id).\
                        order_by(TBL_ACCOUNT_ENTRY.transaction_date.asc(),TBL_ACCOUNT_ENTRY.id.asc())
                            
            total   = AEObj.count()
            AEObj   = AEObj.limit(size).offset((page-1)*size).all()
            t_page  = math.ceil(total / size)
            
            AEObj = [
                {
                    **row._asdict(),
                    'amount': formatNumberRound(row.amount),
                    'inflow': formatNumberRound(row.inflow),
                    'outflow': formatNumberRound(row.outflow),
                    'balance': formatNumberRound(row.balance)
                }
                for row in AEObj
            ]

            if AObj:
                AObj = {
                    **vars(AObj),
                    'balance': formatNumberRound(AObj.balance),
                    'available_bal': formatNumberRound(AObj.available_bal),
                }

        return response_msg(
            title='Account Transaction', 
            msg='Data retrieved successful', 
            code=200, 
            status=True, 
            error={}, 
            data={
                'account': jsonable_encoder(AObj),
                'transactions': jsonable_encoder(AEObj),
                'beginning_balance': jsonable_encoder(BeginningBal),
                'ending_balance': jsonable_encoder(EndBalance),
                'total': total,
                'total_page': t_page,
                'current_page': page,
                'size': size,
            }
        )
        
        
    except Exception as e:
        logger.error(e)
        raise e
    finally:
        db.close()
        

@app.get("/api/v1/wb/account-transaction/download_excel/", tags=['Account Transaction'])
async def download_view_account_transaction(
    account_id: str = None,
    from_date: str = None,
    to_date: str = None,
    size: int = 10,
    page: int = 1,
    lang: str = None,
    current_user: User = Depends(get_current_active_user),
):

    SystemDate  =	helper.loadSystemDate(db)
    FromDate	=	from_date if from_date else SystemDate[:8]+'01'
    ToDate 		=	to_date if to_date else SystemDate
    AccountID	=	account_id 
    result 		=	[]
    
    if AccountID:
        AObj         = db.query(TBL_ACCOUNT).filter(TBL_ACCOUNT.id == AccountID).first()
        Operator     = 1 if AObj.balance_side == 'Dr' else -1
        BeginningBal = getAccountBeginningBalance(AObj, FromDate)
        EndBalance   = getAccountEndBalance(AObj, ToDate)
        debit_case   = case([(TBL_ACCOUNT_ENTRY.debit_credit == 'Dr', TBL_ACCOUNT_ENTRY.amount)], else_=0)*Operator
        credit_case  = case([(TBL_ACCOUNT_ENTRY.debit_credit == 'Cr', TBL_ACCOUNT_ENTRY.amount)], else_=0)*Operator
        
        AEObj = db.query(
            TBL_ACCOUNT_ENTRY.transaction_date,
            TBL_ACCOUNT_ENTRY.transaction_code,
            TBL_ACCOUNT_ENTRY.currency,
            TBL_ACCOUNT_ENTRY.reference,
            TBL_ACCOUNT_ENTRY.operation_id,
            TBL_ACCOUNT_ENTRY.amount,
            TBL_ACCOUNT_ENTRY.debit_credit,
            TBL_ACCOUNT_ENTRY.customer_id,
            TBL_TRANSACTION.description,
            (TBL_CUSTOMER.id+' '+TBL_CUSTOMER.last_name+' '+TBL_CUSTOMER.first_name).label('customer_name'),
            case([(TBL_CUSTOMER.first_name!=None, TBL_CUSTOMER.first_name)], else_='').label('first_name'),
            case([(TBL_CUSTOMER.last_name!=None, TBL_CUSTOMER.last_name)], else_='').label('last_name'),
            case([(TBL_ACCOUNT_ENTRY.debit_credit == AObj.balance_side, TBL_ACCOUNT_ENTRY.amount)], else_=0).label('inflow'),
            case([(TBL_ACCOUNT_ENTRY.debit_credit != AObj.balance_side, TBL_ACCOUNT_ENTRY.amount)], else_=0).label('outflow'),
            (func.sum(debit_case - credit_case).over(order_by=[TBL_ACCOUNT_ENTRY.transaction_date, TBL_ACCOUNT_ENTRY.id]) + BeginningBal).label('balance')
        ).\
        filter(TBL_ACCOUNT_ENTRY.transaction_date.between(FromDate,ToDate)).\
        filter(TBL_ACCOUNT_ENTRY.account_id == AccountID).\
        outerjoin(TBL_TRANSACTION, TBL_TRANSACTION.id == TBL_ACCOUNT_ENTRY.transaction_code).\
        outerjoin(TBL_CUSTOMER, TBL_CUSTOMER.id == TBL_ACCOUNT_ENTRY.customer_id).\
        order_by(TBL_ACCOUNT_ENTRY.transaction_date.asc(),TBL_ACCOUNT_ENTRY.id.asc())
                        
        result   = AEObj.limit(size).offset((page-1)*size).all()

    excel_gen = ExcelGenerator("account_transaction.xlsx")

    # Add multiple sheets
    excel_gen.add_sheet("Account Transaction")

    # Set headers for "Sales"
    consol_bal_headers = [
        "Transaction Date", "Transaction Code", "Currency", "Reference", "Operation ID", 
        "Amount", "Debit Credit", "Customer ID", "Description", "First Name", "Last Name", 
    ]
    
    # Add dynamic data to "Inventory" using column mapping
    consol_bal_column_mapping = {
        "transaction_date": "Transaction Date",
        "transaction_code": "Transaction Code",
        "description"     : "Description",
        "currency"        : "Currency",
        "reference"       : "Reference",
        "operation_id"    : "Operation ID",
        "customer_id"     : "Customer ID",
        "first_name"      : "First Name",
        "last_name"       : "Last Name",
        "inflow"          : "Inflow",
        "outflow"         : "Outflow",
        "balance"         : "Balance"
    }
    
    excel_gen.set_title("Account Transaction", merge_range="A1:K1", sheet_name='Account Transaction')
    
    # Add headers    
    excel_gen.set_header(consol_bal_headers, sheet_name="Account Transaction")
    excel_gen.add_dynamic_rows(jsonable_encoder(result), consol_bal_column_mapping, sheet_name="Account Transaction")

    # Or Get Excel file for API response (in-memory)
    excel_file = excel_gen.get_excel_file()

    # Return the Excel file as a streaming response
    return StreamingResponse(
        excel_file,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=account_transaction.xlsx"}
    )
    