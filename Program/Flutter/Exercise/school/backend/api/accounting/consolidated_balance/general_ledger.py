from api.accounting.chart_of_account.models import TBL_CHART_OF_ACCOUNT
from api.branch.models import TBL_BRANCH
from lib.excel_generator import ExcelGenerator
from lib.render_api import response_msg
from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *
import lib.helper as helper

# Custom route for import file
@app.get("/api/v1/wb/view-general-ledger", tags=['General Ledger'])
async def view_general_ledger(
    branches: str = None,
    year: int = None,
    month: int = None,
    show_zero_balance: bool = False,
    hide_main_gl: bool = False,
    lang: str = "",
    current_user: User = Depends(get_current_active_user),
):
    try:
        lang = lang if lang else current_user.language
        # User permission
        if not core_lib.check_role_permission(current_user.id, 'GeneralLedger', 'VL'):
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
        
        system_date = helper.loadSystemDate(db)
        model       = TBL_CONSOLIDATED_BALANCE
        
        if not year:
            year = system_date.year
        
        if not month:
            month = system_date.month
            
        if month != system_date.month or year != system_date.year:
            model = TBL_CONSOLIDATED_BALANCE_BACKUP
        print(month , system_date.month , year , system_date.year)   
        main_gl_sq = db.query(
            TBL_CHART_OF_ACCOUNT.main_account.label('id'),
            TBL_CHART_OF_ACCOUNT.main_account,
            TBL_CHART_OF_ACCOUNT.currency,
            TBL_CHART_OF_ACCOUNT.balance_side,
            model.branch_id,
            func.sum(model.as_of_balance).label('as_of_balance'),
            func.sum(model.as_of_prev_month).label('as_of_prev_month'),
            func.sum(model.as_of_prev_year).label('as_of_prev_year'),
            func.sum(model.current_month).label('current_month'),
            func.sum(model.current_year).label('current_year'),
            func.sum(model.lcy_as_of_balance).label('lcy_as_of_balance'),
            func.sum(model.lcy_as_of_prev_month).label('lcy_as_of_prev_month'),
            func.sum(model.lcy_as_of_prev_year).label('lcy_as_of_prev_year'),
            func.sum(model.lcy_current_month).label('lcy_current_month'),
            func.sum(model.lcy_current_year).label('lcy_current_year'),
        ).\
        group_by(
            TBL_CHART_OF_ACCOUNT.main_account,
            TBL_CHART_OF_ACCOUNT.currency,
            TBL_CHART_OF_ACCOUNT.balance_side,
            model.branch_id,
        ).\
        filter(model.branch_id.in_(accessible_branch)).\
        order_by(TBL_CHART_OF_ACCOUNT.main_account)
        
        if show_zero_balance:
            print('show_zero_balance 0')
            main_gl_sq = main_gl_sq.outerjoin(model, model.id == TBL_CHART_OF_ACCOUNT.id)
        else:
            main_gl_sq = main_gl_sq.join(model, model.id == TBL_CHART_OF_ACCOUNT.id)
 
        if month != system_date.month or year != system_date.year:
            main_gl_sq = main_gl_sq.filter(model.year==year, model.month==month) 
        
        main_gl_sq = main_gl_sq.subquery()
        
        main_gl_obj = db.query(
            main_gl_sq.c.id,
            TBL_CHART_OF_ACCOUNT.main_account,
            TBL_CHART_OF_ACCOUNT.account_title,
            main_gl_sq.c.branch_id,
            main_gl_sq.c.currency,
            main_gl_sq.c.balance_side,
            main_gl_sq.c.as_of_balance,
            main_gl_sq.c.as_of_prev_month,
            main_gl_sq.c.as_of_prev_year,
            main_gl_sq.c.current_month,
            main_gl_sq.c.current_year,
            main_gl_sq.c.lcy_as_of_balance,
            main_gl_sq.c.lcy_as_of_prev_month,
            main_gl_sq.c.lcy_as_of_prev_year,
            main_gl_sq.c.lcy_current_month,
            main_gl_sq.c.lcy_current_year,
        ).\
        join(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id == main_gl_sq.c.id).subquery()
        
        sub_gl_obj = db.query(
            TBL_CHART_OF_ACCOUNT.id,
            TBL_CHART_OF_ACCOUNT.main_account,
            TBL_CHART_OF_ACCOUNT.account_title,
            TBL_CHART_OF_ACCOUNT.currency,
            TBL_CHART_OF_ACCOUNT.balance_side,
            model.branch_id,
            model.as_of_balance,
            model.as_of_prev_month,
            model.as_of_prev_year,
            model.current_month,
            model.current_year,
            model.lcy_as_of_balance,
            model.lcy_as_of_prev_month,
            model.lcy_as_of_prev_year,
            model.lcy_current_month,
            model.lcy_current_year,
        ).\
        filter(model.branch_id.in_(accessible_branch)).\
        order_by(TBL_CHART_OF_ACCOUNT.id)
        
        if show_zero_balance:
            print('show_zero_balance 1')
            sub_gl_obj = sub_gl_obj.outerjoin(model, model.id == TBL_CHART_OF_ACCOUNT.id)
        else:
            print('show_zero_balance 2')
            sub_gl_obj = sub_gl_obj.join(model, model.id == TBL_CHART_OF_ACCOUNT.id)
         
        if month != system_date.month or year != system_date.year:
            sub_gl_obj = sub_gl_obj.filter(model.year==year, model.month==month)
           
        # print(sub_gl_obj.all(), 'sub_gl_obj') 
        sub_gl_obj = sub_gl_obj.subquery()
        
        if hide_main_gl:
            combined = db.query(
                sub_gl_obj.c.id,
                sub_gl_obj.c.main_account,
                sub_gl_obj.c.account_title,
                sub_gl_obj.c.currency,
                sub_gl_obj.c.branch_id,
                sub_gl_obj.c.balance_side,
                sub_gl_obj.c.as_of_balance,
                sub_gl_obj.c.as_of_prev_month,
                sub_gl_obj.c.as_of_prev_year,
                sub_gl_obj.c.current_month,
                sub_gl_obj.c.current_year,
                sub_gl_obj.c.lcy_as_of_balance,
                sub_gl_obj.c.lcy_as_of_prev_month,
                sub_gl_obj.c.lcy_as_of_prev_year,
                sub_gl_obj.c.lcy_current_month,
                sub_gl_obj.c.lcy_current_year,
            ).order_by(sub_gl_obj.c.currency,sub_gl_obj.c.id)
            
        else:
            combined = db.query(
                main_gl_obj.c.id,
                main_gl_obj.c.main_account,
                main_gl_obj.c.account_title,
                main_gl_obj.c.currency,
                main_gl_obj.c.balance_side,
                main_gl_obj.c.branch_id,
                main_gl_obj.c.as_of_balance,
                main_gl_obj.c.as_of_prev_month,
                main_gl_obj.c.as_of_prev_year,
                main_gl_obj.c.current_month,
                main_gl_obj.c.current_year,
                main_gl_obj.c.lcy_as_of_balance,
                main_gl_obj.c.lcy_as_of_prev_month,
                main_gl_obj.c.lcy_as_of_prev_year,
                main_gl_obj.c.lcy_current_month,
                main_gl_obj.c.lcy_current_year,
            ).\
            union(
                db.query(
                    sub_gl_obj.c.id,
                    sub_gl_obj.c.main_account,
                    sub_gl_obj.c.account_title,
                    sub_gl_obj.c.currency,
                    sub_gl_obj.c.balance_side,
                    sub_gl_obj.c.branch_id,
                    sub_gl_obj.c.as_of_balance,
                    sub_gl_obj.c.as_of_prev_month,
                    sub_gl_obj.c.as_of_prev_year,
                    sub_gl_obj.c.current_month,
                    sub_gl_obj.c.current_year,
                    sub_gl_obj.c.lcy_as_of_balance,
                    sub_gl_obj.c.lcy_as_of_prev_month,
                    sub_gl_obj.c.lcy_as_of_prev_year,
                    sub_gl_obj.c.lcy_current_month,
                    sub_gl_obj.c.lcy_current_year,
                )
            ).order_by(sub_gl_obj.c.currency,sub_gl_obj.c.id)
            
        
        return response_msg(
            title='General Ledger', 
            msg='Data retrieved successful', 
            code=200, 
            status=True, 
            error={}, 
            data={
                # 'main': jsonable_encoder(main_gl_obj.all()),
                # 'sub': jsonable_encoder( sub_gl_obj.all()),
                'combined': jsonable_encoder( combined.all()),
                'total': combined.count(),
                'total_page': 1,
                'current_page': 1,
                'size': combined.count(),
            }
        )
            
    except Exception as e:
        logger.error(e)
        raise e
    
    finally:
        db.close()
        
        
@app.get("/api/v1/wb/view-general-ledger/download_excel/", tags=['General Ledger'])
async def download_view_general_ledger(
    branches: str = None,
    year: int = None,
    month: int = None,
    show_zero_balance: bool = False,
    hide_main_gl: bool = False,
    lang: str = "",
    current_user: User = Depends(get_current_active_user),
):
    
    lang = lang if lang else current_user.language
    # User permission
    if not core_lib.check_role_permission(current_user.id, 'GeneralLedger', 'VL'):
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
    
    system_date = helper.loadSystemDate(db)
    model   =   TBL_CONSOLIDATED_BALANCE
    
    if not year:
        year = system_date.year
    
    if not month:
        month = system_date.month
        
    if month != system_date.month or year != system_date.year:
        model = TBL_CONSOLIDATED_BALANCE_BACKUP
        
    main_gl_sq = db.query(
        TBL_CHART_OF_ACCOUNT.main_account.label('id'),
        TBL_CHART_OF_ACCOUNT.main_account,
        TBL_CHART_OF_ACCOUNT.currency,
        TBL_CHART_OF_ACCOUNT.balance_side,
        func.sum(model.as_of_balance).label('as_of_balance'),
        func.sum(model.as_of_prev_month).label('as_of_prev_month'),
        func.sum(model.as_of_prev_year).label('as_of_prev_year'),
        func.sum(model.current_month).label('current_month'),
        func.sum(model.current_year).label('current_year'),
        func.sum(model.lcy_as_of_balance).label('lcy_as_of_balance'),
        func.sum(model.lcy_as_of_prev_month).label('lcy_as_of_prev_month'),
        func.sum(model.lcy_as_of_prev_year).label('lcy_as_of_prev_year'),
        func.sum(model.lcy_current_month).label('lcy_current_month'),
        func.sum(model.lcy_current_year).label('lcy_current_year'),
    ).\
    group_by(
        TBL_CHART_OF_ACCOUNT.main_account,
        TBL_CHART_OF_ACCOUNT.currency,
        TBL_CHART_OF_ACCOUNT.balance_side,
    ).\
    filter(model.branch_id.in_(accessible_branch)).\
    order_by(TBL_CHART_OF_ACCOUNT.main_account)
    
    if show_zero_balance:
        main_gl_sq = main_gl_sq.outerjoin(model, model.id == TBL_CHART_OF_ACCOUNT.id)
    else:
        main_gl_sq = main_gl_sq.join(model, model.id == TBL_CHART_OF_ACCOUNT.id)

    if month != system_date.month or year != system_date.year:
        main_gl_sq = main_gl_sq.filter(model.year==year, model.month==month) 
    
    main_gl_sq = main_gl_sq.subquery()
    
    main_gl_obj = db.query(
        main_gl_sq.c.id,
        TBL_CHART_OF_ACCOUNT.main_account,
        TBL_CHART_OF_ACCOUNT.account_title,
        main_gl_sq.c.currency,
        main_gl_sq.c.balance_side,
        main_gl_sq.c.as_of_balance,
        main_gl_sq.c.as_of_prev_month,
        main_gl_sq.c.as_of_prev_year,
        main_gl_sq.c.current_month,
        main_gl_sq.c.current_year,
        main_gl_sq.c.lcy_as_of_balance,
        main_gl_sq.c.lcy_as_of_prev_month,
        main_gl_sq.c.lcy_as_of_prev_year,
        main_gl_sq.c.lcy_current_month,
        main_gl_sq.c.lcy_current_year,
    ).\
    join(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id == main_gl_sq.c.id).subquery()
    
    sub_gl_obj = db.query(
        TBL_CHART_OF_ACCOUNT.id,
        TBL_CHART_OF_ACCOUNT.main_account,
        TBL_CHART_OF_ACCOUNT.account_title,
        TBL_CHART_OF_ACCOUNT.currency,
        TBL_CHART_OF_ACCOUNT.balance_side,
        model.as_of_balance,
        model.as_of_prev_month,
        model.as_of_prev_year,
        model.current_month,
        model.current_year,
        model.lcy_as_of_balance,
        model.lcy_as_of_prev_month,
        model.lcy_as_of_prev_year,
        model.lcy_current_month,
        model.lcy_current_year,
    ).\
    filter(model.branch_id.in_(accessible_branch)).\
    order_by(TBL_CHART_OF_ACCOUNT.id)
    
    if show_zero_balance:
        sub_gl_obj = sub_gl_obj.outerjoin(model, model.id == TBL_CHART_OF_ACCOUNT.id)
    else:
        sub_gl_obj = sub_gl_obj.join(model, model.id == TBL_CHART_OF_ACCOUNT.id)
        
    if month != system_date.month or year != system_date.year:
        sub_gl_obj = sub_gl_obj.filter(model.year==year, model.month==month)
        
    sub_gl_obj = sub_gl_obj.subquery()
    
    if hide_main_gl:
        combined = db.query(
            sub_gl_obj.c.id,
            sub_gl_obj.c.main_account,
            sub_gl_obj.c.account_title,
            sub_gl_obj.c.currency,
            sub_gl_obj.c.balance_side,
            sub_gl_obj.c.as_of_balance,
            sub_gl_obj.c.as_of_prev_month,
            sub_gl_obj.c.as_of_prev_year,
            sub_gl_obj.c.current_month,
            sub_gl_obj.c.current_year,
            sub_gl_obj.c.lcy_as_of_balance,
            sub_gl_obj.c.lcy_as_of_prev_month,
            sub_gl_obj.c.lcy_as_of_prev_year,
            sub_gl_obj.c.lcy_current_month,
            sub_gl_obj.c.lcy_current_year,
        ).order_by(sub_gl_obj.c.currency,sub_gl_obj.c.id)
        
    else:
        combined = db.query(
            main_gl_obj.c.id,
            main_gl_obj.c.main_account,
            main_gl_obj.c.account_title,
            main_gl_obj.c.currency,
            main_gl_obj.c.balance_side,
            main_gl_obj.c.as_of_balance,
            main_gl_obj.c.as_of_prev_month,
            main_gl_obj.c.as_of_prev_year,
            main_gl_obj.c.current_month,
            main_gl_obj.c.current_year,
            main_gl_obj.c.lcy_as_of_balance,
            main_gl_obj.c.lcy_as_of_prev_month,
            main_gl_obj.c.lcy_as_of_prev_year,
            main_gl_obj.c.lcy_current_month,
            main_gl_obj.c.lcy_current_year,
        ).\
        union(
            db.query(
                sub_gl_obj.c.id,
                sub_gl_obj.c.main_account,
                sub_gl_obj.c.account_title,
                sub_gl_obj.c.currency,
                sub_gl_obj.c.balance_side,
                sub_gl_obj.c.as_of_balance,
                sub_gl_obj.c.as_of_prev_month,
                sub_gl_obj.c.as_of_prev_year,
                sub_gl_obj.c.current_month,
                sub_gl_obj.c.current_year,
                sub_gl_obj.c.lcy_as_of_balance,
                sub_gl_obj.c.lcy_as_of_prev_month,
                sub_gl_obj.c.lcy_as_of_prev_year,
                sub_gl_obj.c.lcy_current_month,
                sub_gl_obj.c.lcy_current_year,
            )
        ).order_by(sub_gl_obj.c.currency,sub_gl_obj.c.id)
    
    result = combined.all()
    
    excel_gen = ExcelGenerator("general_ledger.xlsx")

    # Add multiple sheets
    excel_gen.add_sheet("General Ledger")

    # Set headers for "Sales"
    consol_bal_headers = [
        "ID", "Account Title", "Currency", "Balance Side", 
        "As Of Balance ", "Current Year", "Current Month",
        "LCY As Of Balance ", "LCY Current Year", "LCY Current Month"
    ]
    
    # Add dynamic data to "Inventory" using column mapping
    consol_bal_column_mapping = {
        "id" : "ID",
        "account_title" : "Account Title", 
        "currency" : "Currency", 
        "balance_side" : "Balance Side", 
        "as_of_balance" : "As Of Balance ",
        "current_year" : "Current Year",
        "current_month" : "Current Month",
        "lcy_as_of_balance" : "LCY As Of Balance ",
        "lcy_current_year" : "LCY Current Year",
        "lcy_current_month" : "LCY Current Month"
    }
    
    excel_gen.set_title("General Ledger", merge_range="A1:J1", sheet_name='General Ledger')
    
    # Add headers    
    excel_gen.set_header(consol_bal_headers, sheet_name="General Ledger")
    excel_gen.add_dynamic_rows(jsonable_encoder(result), consol_bal_column_mapping, sheet_name="General Ledger")

    # Or Get Excel file for API response (in-memory)
    excel_file = excel_gen.get_excel_file()

    # Return the Excel file as a streaming response
    return StreamingResponse(
        excel_file,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=general_ledger.xlsx"}
    )