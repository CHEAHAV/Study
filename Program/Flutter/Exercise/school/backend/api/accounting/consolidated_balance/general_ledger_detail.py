from api.accounting.chart_of_account.models import TBL_CHART_OF_ACCOUNT
from api.accounting.transaction.models import TBL_TRANSACTION
from api.branch.models import TBL_BRANCH
from lib.excel_generator import ExcelGenerator
from lib.render_api import response_msg
from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *
import lib.helper as helper


def getGLBeginningBalance(GLObj, FromDate):

    try:
        
        GLId = GLObj.id
        FromDate = str(FromDate)
        BeginBalance = 0
        
        TotalGLObj = db.query(TBL_DAILY_COA_BALANCE).\
                    filter(TBL_DAILY_COA_BALANCE.chart_of_account == GLId).\
                    filter(TBL_DAILY_COA_BALANCE.system_date < FromDate).\
                    order_by(TBL_DAILY_COA_BALANCE.system_date.desc()).\
                    first()
                    
        if TotalGLObj:
            BeginBalance = TotalGLObj.amount

        return BeginBalance
    except:
        raise
    
def getGLEndBalance(GLObj, ToDate):

    try:
        GLId      = GLObj.id
        BranchId   = GLObj.branch_id
        ToDate     = str(ToDate)
        EndBalance = 0
        SystemDate = str(helper.loadSystemDate(db))
        
        if ToDate == SystemDate:
            GLAccObj = db.query(TBL_CONSOLIDATED_BALANCE).\
                filter(TBL_CONSOLIDATED_BALANCE.id == GLId).\
                filter(TBL_CONSOLIDATED_BALANCE.branch_id == BranchId).\
                first()
            if GLAccObj:
                EndBalance	=	GLAccObj.as_of_balance
        else:
            GLAccObj = db.query(TBL_DAILY_COA_BALANCE).\
                filter(TBL_DAILY_COA_BALANCE.chart_of_account == GLId).\
                filter(TBL_DAILY_COA_BALANCE.system_date < ToDate).\
                filter(TBL_DAILY_COA_BALANCE.branch_id == BranchId).\
                order_by(TBL_DAILY_COA_BALANCE.system_date.desc()).first()
            if GLAccObj:
                EndBalance	=	GLAccObj.amount

        return EndBalance
    except:
        raise
    

# Custom route for import file
@app.get("/api/v1/wb/gl-detail", tags=['General Ledger Detail'])
async def view_gl_detail(
    gl_id: str,
    branch: str = None,
    from_date: str = None,
    to_date: str = None,
    size: int = 10,
    rounding: bool = False,
    page: int = 1,
    lang: str = None,
    current_user: User = Depends(get_current_active_user),
):
    try:
        SystemDate = helper.loadSystemDate(db)
        date_str = SystemDate.strftime('%Y-%m-%d')
        FromDate = from_date if from_date else date_str[:8]+'01'
        ToDate = to_date if to_date else SystemDate
        
        GLObj =	None
        JournalObj = None
        BeginningBal = 0
        total = 0
        t_page = 0
        filters = []
        
        format_amt	= 'FM9,999,999,990.00' if rounding else 'FM9,999,990.000000000'
        
        if gl_id:
            filters.append(TBL_JOURNAL.chart_of_account == gl_id)
            filters.append(TBL_JOURNAL.transaction_date.between(FromDate, ToDate))
            
            if branch:
                filters.append(TBL_JOURNAL.branch_id == branch)
            
            # GL info
            GLObj =	db.query(TBL_CHART_OF_ACCOUNT).\
                        filter(TBL_CHART_OF_ACCOUNT.id == gl_id).first()
            
            Operator = 1 if GLObj.balance_side == 'Dr' else -1
            BeginningBal = getGLBeginningBalance(GLObj, FromDate)
            EndBalance = getGLEndBalance(GLObj, ToDate)
            
            debit_case   = case([(TBL_JOURNAL.debit_credit == 'Dr', TBL_JOURNAL.amount)], else_=0)*Operator
            credit_case  = case([(TBL_JOURNAL.debit_credit == 'Cr', TBL_JOURNAL.amount)], else_=0)*Operator
            
            JournalObj = db.query(
                            TBL_JOURNAL.transaction_date,
                            TBL_JOURNAL.chart_of_account,
                            (TBL_JOURNAL.transaction_code+' - '+ TBL_TRANSACTION.description).label('transaction_code'),
                            TBL_JOURNAL.currency,
                            TBL_JOURNAL.reference,
                            TBL_JOURNAL.operation_id,
                            func.to_char(TBL_JOURNAL.amount, format_amt).label("amount"),
                            TBL_JOURNAL.debit_credit,
                            func.to_char(case([(TBL_JOURNAL.debit_credit == GLObj.balance_side, TBL_JOURNAL.amount)], else_=0), format_amt).label('inflow'),
                            func.to_char(case([(TBL_JOURNAL.debit_credit != GLObj.balance_side, TBL_JOURNAL.amount)], else_=0), format_amt).label('outflow'),
                            (func.sum(debit_case - credit_case).over(order_by=[TBL_JOURNAL.transaction_date, TBL_JOURNAL.id]) + BeginningBal).label('balance')
                        ).\
                        filter(*filters).\
                        outerjoin(TBL_TRANSACTION, TBL_TRANSACTION.id == TBL_JOURNAL.transaction_code).\
                        order_by(TBL_JOURNAL.transaction_date.asc(), TBL_JOURNAL.id.asc())
            
            total = JournalObj.count()
            JournalObj = JournalObj.limit(size).offset((page-1)*size).all()
            t_page  = math.ceil(total / size)

        return response_msg(
            title='Account Transaction', 
            msg='Data retrieved successful', 
            code=200, 
            status=True, 
            error={}, 
            data={
                'chart_of_account': jsonable_encoder(GLObj),
                'transactions': jsonable_encoder(JournalObj),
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
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred during load data: " + str(e)
        )
    finally:
        db.close()
        

@app.get("/api/v1/wb/gl-detail/download_excel", tags=['General Ledger Detail'])
def gl_detail_download_excel(
    gl_id: str,
    branch: str = None,
    from_date: str = None,
    to_date: str = None,
    size: int = 10,
    rounding: bool = False,
    page: int = 1,
    lang: str = None,
    current_user: User = Depends(get_current_active_user),
):
    
    SystemDate = helper.loadSystemDate(db)
    date_str = SystemDate.strftime('%Y-%m-%d')
    FromDate = from_date if from_date else date_str[:8]+'01'
    ToDate = to_date if to_date else SystemDate
    
    GLObj =	None
    JournalObj = None
    BeginningBal = 0
    filters = []
    
    format_amt	= 'FM9,999,999,990.00' if rounding else 'FM9,999,990.000000000'
    
    if gl_id:
        
        filters.append(TBL_JOURNAL.chart_of_account == gl_id)
        filters.append(TBL_JOURNAL.transaction_date.between(FromDate, ToDate))
        
        if branch:
            filters.append(TBL_JOURNAL.branch_id == branch)
        
        # GL info
        GLObj =	db.query(TBL_CHART_OF_ACCOUNT).\
                    filter(TBL_CHART_OF_ACCOUNT.id == gl_id).first()
        
        Operator = 1 if GLObj.balance_side == 'Dr' else -1
        BeginningBal = getGLBeginningBalance(GLObj, FromDate)
        
        debit_case   = case([(TBL_JOURNAL.debit_credit == 'Dr', TBL_JOURNAL.amount)], else_=0)*Operator
        credit_case  = case([(TBL_JOURNAL.debit_credit == 'Cr', TBL_JOURNAL.amount)], else_=0)*Operator

        JournalObj = db.query(
                        TBL_JOURNAL.transaction_date,
                        TBL_JOURNAL.chart_of_account,
                        TBL_JOURNAL.transaction_code,
                        TBL_JOURNAL.currency,
                        TBL_JOURNAL.reference,
                        TBL_JOURNAL.operation_id,
                        func.to_char(TBL_JOURNAL.amount, format_amt).label("amount"),
                        TBL_JOURNAL.debit_credit,
                        TBL_TRANSACTION.description,
                        func.to_char(case([(TBL_JOURNAL.debit_credit == GLObj.balance_side, TBL_JOURNAL.amount)], else_=0), format_amt).label('inflow'),
                        func.to_char(case([(TBL_JOURNAL.debit_credit != GLObj.balance_side, TBL_JOURNAL.amount)], else_=0), format_amt).label('outflow'),
                        (func.sum(debit_case - credit_case).over(order_by=[TBL_JOURNAL.transaction_date, TBL_JOURNAL.id]) + BeginningBal).label('balance')
                    ).\
                    filter(*filters).\
                    outerjoin(TBL_TRANSACTION, TBL_TRANSACTION.id == TBL_JOURNAL.transaction_code).\
                    order_by(TBL_JOURNAL.transaction_date.asc(), TBL_JOURNAL.id.asc())
        
        JournalObj = JournalObj.limit(size).offset((page-1)*size).all()
    
    excel_gen = ExcelGenerator("gl_detail_balance.xlsx")

    # Add multiple sheets
    excel_gen.add_sheet("General Ledger Detail")

    # Set headers for "Sales"
    gl_detail_headers = [
        "Transaction Date", "Transaction Code",  "Operation ID", "Reference",
        "In Balance", "Out Balance", "Balance"
    ]
    
    # Add dynamic data to "Inventory" using column mapping
    gl_detail_column_mapping = {
        "transaction_date" : "Transaction Date", 
        "transaction_code" : "Transaction Code",
        "operation_id" : "Operation ID",
        "reference" : "Reference",
        "inflow" : "In Balance",
        "outflow" : "Out Balance",
        "balance" : "Balance"
    }
    
    excel_gen.set_title("General Ledger Detail", merge_range="A1:G1", sheet_name='General Ledger Detail')
    
    # Add headers    
    excel_gen.set_header(gl_detail_headers, sheet_name="General Ledger Detail")
    excel_gen.add_dynamic_rows(jsonable_encoder(JournalObj), gl_detail_column_mapping, sheet_name="General Ledger Detail")

    # Or Get Excel file for API response (in-memory)
    excel_file = excel_gen.get_excel_file()

    # Return the Excel file as a streaming response
    return StreamingResponse(
        excel_file,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=gl_detail_balance.xlsx"}
    )