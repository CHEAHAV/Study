from api.accounting.chart_of_account.models import TBL_CHART_OF_ACCOUNT
from api.branch.models import TBL_BRANCH
from lib.render_api import response_msg
from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *
import lib.helper as helper
from sqlalchemy import Float
from lib.excel_generator import ExcelGenerator

# Custom route for import file
@app.get("/api/v1/wb/view-trial-balance", tags=['Trial Balance'])
async def view_trial_balance(
    branches: str = None,
    year: int = None,
    month: int = None,
    currency: str = None,
    hide_main_gl: bool = False,
    lang: str = "",
    rounding: bool = False,
    hide_zero_bal: bool = False,
    current_user: User = Depends(get_current_active_user),
):
    try:
        lang = lang if lang else current_user.language
        # User permission
        if not core_lib.check_role_permission(current_user.id, 'TrialBalance', 'VL'):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=core_lib.getLang('permission_denied', lang=lang)
            )
            
        if not branches:
            branches = [current_user.working_branch]
        else:
            branches = branches.split(',')
            
        Format	= 'FM9,999,999,990.00' if rounding else 'FM9,999,990.000000000'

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
            
        if currency:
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
                
            ).\
            join(model, model.id == TBL_CHART_OF_ACCOUNT.id).\
            group_by(
                TBL_CHART_OF_ACCOUNT.main_account,
                TBL_CHART_OF_ACCOUNT.currency,
                TBL_CHART_OF_ACCOUNT.balance_side,
            ).\
            filter(model.branch_id.in_(accessible_branch)).\
            filter(model.currency==currency).\
            order_by(TBL_CHART_OF_ACCOUNT.main_account)
        else:
            main_gl_sq = db.query(
                TBL_CHART_OF_ACCOUNT.main_account.label('id'),
                TBL_CHART_OF_ACCOUNT.main_account,
                TBL_CHART_OF_ACCOUNT.currency,
                TBL_CHART_OF_ACCOUNT.balance_side,
                func.sum(model.lcy_as_of_balance).label('as_of_balance'),
                func.sum(model.lcy_as_of_prev_month).label('as_of_prev_month'),
                func.sum(model.lcy_as_of_prev_year).label('as_of_prev_year'),
                func.sum(model.lcy_current_month).label('current_month'),
                func.sum(model.lcy_current_year).label('current_year'),
            ).\
            join(model, model.id == TBL_CHART_OF_ACCOUNT.id).\
            group_by(
                TBL_CHART_OF_ACCOUNT.main_account,
                TBL_CHART_OF_ACCOUNT.currency,
                TBL_CHART_OF_ACCOUNT.balance_side,
            ).\
            filter(model.branch_id.in_(accessible_branch)).\
            order_by(TBL_CHART_OF_ACCOUNT.main_account)
        
        if month != system_date.month or year != system_date.year:
            main_gl_sq = main_gl_sq.filter(model.year==year, model.month==month) 
        
        if hide_zero_bal:
            main_gl_sq = main_gl_sq.filter(
                model.as_of_balance > 0,
                model.as_of_prev_month > 0,
                model.as_of_prev_year > 0,
                model.current_month > 0,
                model.current_year > 0
            )
        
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
        ).\
        join(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id == main_gl_sq.c.id).subquery()
        
        if currency:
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
            ).\
            join(model, model.id == TBL_CHART_OF_ACCOUNT.id).\
            filter(model.branch_id.in_(accessible_branch)).\
            filter(model.currency==currency).\
            order_by(TBL_CHART_OF_ACCOUNT.id)
        else:
            sub_gl_obj = db.query(
                TBL_CHART_OF_ACCOUNT.id,
                TBL_CHART_OF_ACCOUNT.main_account,
                TBL_CHART_OF_ACCOUNT.account_title,
                TBL_CHART_OF_ACCOUNT.currency,
                TBL_CHART_OF_ACCOUNT.balance_side,
                model.lcy_as_of_balance.label('as_of_balance'),
                model.lcy_as_of_prev_month.label('as_of_prev_month'),
                model.lcy_as_of_prev_year.label('as_of_prev_year'),
                model.lcy_current_month.label('current_month'),
                model.lcy_current_year.label('current_year'),
            ).\
            join(model, model.id == TBL_CHART_OF_ACCOUNT.id).\
            filter(model.branch_id.in_(accessible_branch)).\
            order_by(TBL_CHART_OF_ACCOUNT.id)
        
        if month != system_date.month or year != system_date.year:
            sub_gl_obj = sub_gl_obj.filter(model.year==year, model.month==month)
        
        if hide_zero_bal:
            sub_gl_obj = sub_gl_obj.filter(
                model.as_of_balance > 0,
                model.as_of_prev_month > 0,
                model.as_of_prev_year > 0,
                model.current_month > 0,
                model.current_year > 0,
                model.as_of_balance > 0,
                model.as_of_prev_month > 0,
                model.as_of_prev_year > 0,
                model.current_month > 0,
                model.current_year > 0
            )
            
        sub_gl_obj = sub_gl_obj.subquery()

        sum_dr_cr = db.query(
            func.sum(case([(sub_gl_obj.c.balance_side == 'Dr', func.coalesce(sub_gl_obj.c.as_of_balance, 0))], else_=0)).label('dr_as_of_balance'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Dr', func.coalesce(sub_gl_obj.c.as_of_prev_month, 0))], else_=0)).label('dr_as_of_prev_month'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Dr', func.coalesce(sub_gl_obj.c.as_of_prev_year, 0))], else_=0)).label('dr_as_of_prev_year'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Dr', func.coalesce(sub_gl_obj.c.current_month, 0))], else_=0)).label('dr_current_month'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Dr', func.coalesce(sub_gl_obj.c.current_year, 0))], else_=0)).label('dr_current_year'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Cr', func.coalesce(sub_gl_obj.c.as_of_balance, 0))], else_=0)).label('cr_as_of_balance'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Cr', func.coalesce(sub_gl_obj.c.as_of_prev_month, 0))], else_=0)).label('cr_as_of_prev_month'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Cr', func.coalesce(sub_gl_obj.c.as_of_prev_year, 0))], else_=0)).label('cr_as_of_prev_year'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Cr', func.coalesce(sub_gl_obj.c.current_month, 0))], else_=0)).label('cr_current_month'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Cr', func.coalesce(sub_gl_obj.c.current_year, 0))], else_=0)).label('cr_current_year'),
        ).first()
        
        if hide_main_gl:
            combined = db.query(
                        sub_gl_obj.c.id,
                        sub_gl_obj.c.main_account,
                        sub_gl_obj.c.account_title,
                        sub_gl_obj.c.currency,
                        sub_gl_obj.c.balance_side,
                        func.to_char(sub_gl_obj.c.as_of_balance, Format).label("as_of_balance"),
                        func.to_char(sub_gl_obj.c.as_of_prev_month, Format).label("as_of_prev_month"),
                        func.to_char(sub_gl_obj.c.as_of_prev_year, Format).label("as_of_prev_year"),
                        func.to_char(sub_gl_obj.c.current_month, Format).label("current_month"),
                        func.to_char(sub_gl_obj.c.current_year, Format).label("current_year"),
                    ).order_by(sub_gl_obj.c.id)
            
        else:
            combined = db.query(
                main_gl_obj.c.id,
                main_gl_obj.c.main_account,
                main_gl_obj.c.account_title,
                main_gl_obj.c.currency,
                main_gl_obj.c.balance_side,
                func.to_char(main_gl_obj.c.as_of_balance, Format).label("as_of_balance"),
                func.to_char(main_gl_obj.c.as_of_prev_month, Format).label("as_of_prev_month"),
                func.to_char(main_gl_obj.c.as_of_prev_year, Format).label("as_of_prev_year"),
                func.to_char(main_gl_obj.c.current_month, Format).label("current_month"),
                func.to_char(main_gl_obj.c.current_year, Format).label("current_year"),
            ).\
            union(
                db.query(
                    sub_gl_obj.c.id,
                    sub_gl_obj.c.main_account,
                    sub_gl_obj.c.account_title,
                    sub_gl_obj.c.currency,
                    sub_gl_obj.c.balance_side,
                    func.to_char(sub_gl_obj.c.as_of_balance, Format).label("as_of_balance"),
                    func.to_char(sub_gl_obj.c.as_of_prev_month, Format).label("as_of_prev_month"),
                    func.to_char(sub_gl_obj.c.as_of_prev_year, Format).label("as_of_prev_year"),
                    func.to_char(sub_gl_obj.c.current_month, Format).label("current_month"),
                    func.to_char(sub_gl_obj.c.current_year, Format).label("current_year"),
                )
            )            
            combined = combined.order_by(main_gl_obj.c.currency,main_gl_obj.c.id)
        
        
        return response_msg(
            title='Trial Balance', 
            msg='Data retrieved successful', 
            code=200, 
            status=True, 
            error={}, 
            data={
                # 'main': jsonable_encoder(main_gl_obj.all()),
                # 'sub': jsonable_encoder( sub_gl_obj.all()),
                'combined': jsonable_encoder( combined.all()),
                'sum_dr_cr': jsonable_encoder(sum_dr_cr),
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
        

@app.get("/api/v1/wb/view-trial-balance/download_excel/", tags=['Trial Balance'])
async def download_view_trial_balance(
    branches: str = None,
    year: int = None,
    month: int = None,
    currency: str = None,
    hide_main_gl: bool = False,
    lang: str = "",
    rounding: bool = False,
    hide_zero_bal: bool = False,
    current_user: User = Depends(get_current_active_user),
):
    
    lang = lang if lang else current_user.language
    # User permission
    if not core_lib.check_role_permission(current_user.id, 'TrialBalance', 'VL'):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=core_lib.getLang('permission_denied', lang=lang)
        )
        
    if not branches:
        branches = [current_user.working_branch]
    else:
        branches = branches.split(',')
        
    Format	= 'FM9,999,999,990.00' if rounding else 'FM9,999,990.000000000'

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
        
    if currency:
        main_gl_sq = db.query(
            TBL_CHART_OF_ACCOUNT.main_account.label('id'),
            TBL_CHART_OF_ACCOUNT.main_account,
            TBL_CHART_OF_ACCOUNT.currency,
            TBL_CHART_OF_ACCOUNT.balance_side,
            # func.sum(model.as_of_balance).label('as_of_balance'),
            # func.sum(model.as_of_prev_month).label('as_of_prev_month'),
            # func.sum(model.as_of_prev_year).label('as_of_prev_year'),
            # func.sum(model.current_month).label('current_month'),
            # func.sum(model.current_year).label('current_year'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Dr', func.coalesce(sub_gl_obj.c.as_of_balance, 0))], else_=0)).label('dr_as_of_balance'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Dr', func.coalesce(sub_gl_obj.c.as_of_prev_month, 0))], else_=0)).label('dr_as_of_prev_month'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Dr', func.coalesce(sub_gl_obj.c.as_of_prev_year, 0))], else_=0)).label('dr_as_of_prev_year'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Dr', func.coalesce(sub_gl_obj.c.current_month, 0))], else_=0)).label('dr_current_month'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Dr', func.coalesce(sub_gl_obj.c.current_year, 0))], else_=0)).label('dr_current_year'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Cr', func.coalesce(sub_gl_obj.c.as_of_balance, 0))], else_=0)).label('cr_as_of_balance'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Cr', func.coalesce(sub_gl_obj.c.as_of_prev_month, 0))], else_=0)).label('cr_as_of_prev_month'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Cr', func.coalesce(sub_gl_obj.c.as_of_prev_year, 0))], else_=0)).label('cr_as_of_prev_year'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Cr', func.coalesce(sub_gl_obj.c.current_month, 0))], else_=0)).label('cr_current_month'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Cr', func.coalesce(sub_gl_obj.c.current_year, 0))], else_=0)).label('cr_current_year'),
        ).\
        join(model, model.id == TBL_CHART_OF_ACCOUNT.id).\
        group_by(
            TBL_CHART_OF_ACCOUNT.main_account,
            TBL_CHART_OF_ACCOUNT.currency,
            TBL_CHART_OF_ACCOUNT.balance_side,
        ).\
        filter(model.branch_id.in_(accessible_branch)).\
        filter(model.currency==currency).\
        order_by(TBL_CHART_OF_ACCOUNT.main_account)
    else:
        main_gl_sq = db.query(
            TBL_CHART_OF_ACCOUNT.main_account.label('id'),
            TBL_CHART_OF_ACCOUNT.main_account,
            TBL_CHART_OF_ACCOUNT.currency,
            TBL_CHART_OF_ACCOUNT.balance_side,
            # func.sum(model.lcy_as_of_balance).label('as_of_balance'),
            # func.sum(model.lcy_as_of_prev_month).label('as_of_prev_month'),
            # func.sum(model.lcy_as_of_prev_year).label('as_of_prev_year'),
            # func.sum(model.lcy_current_month).label('current_month'),
            # func.sum(model.lcy_current_year).label('current_year'),
            func.sum(case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Dr', func.coalesce(model.lcy_as_of_balance, 0))], else_=0)).label('dr_as_of_balance'),
            func.sum(case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Dr', func.coalesce(model.lcy_as_of_prev_month, 0))], else_=0)).label('dr_as_of_prev_month'),
            func.sum(case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Dr', func.coalesce(model.lcy_as_of_prev_year, 0))], else_=0)).label('dr_as_of_prev_year'),
            func.sum(case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Dr', func.coalesce(model.lcy_current_month, 0))], else_=0)).label('dr_current_month'),
            func.sum(case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Dr', func.coalesce(model.lcy_current_year, 0))], else_=0)).label('dr_current_year'),
            func.sum(case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Cr', func.coalesce(model.lcy_as_of_balance, 0))], else_=0)).label('cr_as_of_balance'),
            func.sum(case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Cr', func.coalesce(model.lcy_as_of_prev_month, 0))], else_=0)).label('cr_as_of_prev_month'),
            func.sum(case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Cr', func.coalesce(model.lcy_as_of_prev_year, 0))], else_=0)).label('cr_as_of_prev_year'),
            func.sum(case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Cr', func.coalesce(model.lcy_current_month, 0))], else_=0)).label('cr_current_month'),
            func.sum(case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Cr', func.coalesce(model.lcy_current_year, 0))], else_=0)).label('cr_current_year'),
        ).\
        join(model, model.id == TBL_CHART_OF_ACCOUNT.id).\
        group_by(
            TBL_CHART_OF_ACCOUNT.main_account,
            TBL_CHART_OF_ACCOUNT.currency,
            TBL_CHART_OF_ACCOUNT.balance_side,
        ).\
        filter(model.branch_id.in_(accessible_branch)).\
        order_by(TBL_CHART_OF_ACCOUNT.main_account)
    
    if month != system_date.month and year != system_date.year:
        main_gl_sq = main_gl_sq.filter(model.year==year, model.month==month) 
    
    if hide_zero_bal:
        main_gl_sq = main_gl_sq.filter(
            model.as_of_balance > 0,
            model.as_of_prev_month > 0,
            model.as_of_prev_year > 0,
            model.current_month > 0,
            model.current_year > 0,
        )
    
    main_gl_sq = main_gl_sq.subquery()
    
    main_gl_obj = db.query(
        main_gl_sq.c.id,
        TBL_CHART_OF_ACCOUNT.main_account,
        TBL_CHART_OF_ACCOUNT.account_title,
        main_gl_sq.c.currency,
        main_gl_sq.c.balance_side,
        main_gl_sq.c.dr_as_of_balance,
        main_gl_sq.c.dr_as_of_prev_month,
        main_gl_sq.c.dr_as_of_prev_year,
        main_gl_sq.c.dr_current_month,
        main_gl_sq.c.dr_current_year,
        main_gl_sq.c.cr_as_of_balance,
        main_gl_sq.c.cr_as_of_prev_month,
        main_gl_sq.c.cr_as_of_prev_year,
        main_gl_sq.c.cr_current_month,
        main_gl_sq.c.cr_current_year,
    ).\
    join(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id == main_gl_sq.c.id).subquery()
    
    if currency:
        sub_gl_obj = db.query(
            TBL_CHART_OF_ACCOUNT.id,
            TBL_CHART_OF_ACCOUNT.main_account,
            TBL_CHART_OF_ACCOUNT.account_title,
            TBL_CHART_OF_ACCOUNT.currency,
            TBL_CHART_OF_ACCOUNT.balance_side,
            case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Dr', func.coalesce(model.as_of_balance, 0))], else_=0).label('dr_as_of_balance'),
            case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Dr', func.coalesce(model.as_of_prev_month, 0))], else_=0).label('dr_as_of_prev_month'),
            case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Dr', func.coalesce(model.as_of_prev_year, 0))], else_=0).label('dr_as_of_prev_year'),
            case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Dr', func.coalesce(model.current_month, 0))], else_=0).label('dr_current_month'),
            case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Dr', func.coalesce(model.current_year, 0))], else_=0).label('dr_current_year'),
            case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Cr', func.coalesce(model.as_of_balance, 0))], else_=0).label('cr_as_of_balance'),
            case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Cr', func.coalesce(model.as_of_prev_month, 0))], else_=0).label('cr_as_of_prev_month'),
            case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Cr', func.coalesce(model.as_of_prev_year, 0))], else_=0).label('cr_as_of_prev_year'),
            case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Cr', func.coalesce(model.current_month, 0))], else_=0).label('cr_current_month'),
            case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Cr', func.coalesce(model.current_year, 0))], else_=0).label('cr_current_year'),
        ).\
        join(model, model.id == TBL_CHART_OF_ACCOUNT.id).\
        filter(model.branch_id.in_(accessible_branch)).\
        filter(model.currency==currency).\
        order_by(TBL_CHART_OF_ACCOUNT.id)
    else:
        sub_gl_obj = db.query(
            TBL_CHART_OF_ACCOUNT.id,
            TBL_CHART_OF_ACCOUNT.main_account,
            TBL_CHART_OF_ACCOUNT.account_title,
            TBL_CHART_OF_ACCOUNT.currency,
            TBL_CHART_OF_ACCOUNT.balance_side,
            # model.lcy_as_of_balance.label('as_of_balance'),
            # model.lcy_as_of_prev_month.label('as_of_prev_month'),
            # model.lcy_as_of_prev_year.label('as_of_prev_year'),
            # model.lcy_current_month.label('current_month'),
            # model.lcy_current_year.label('current_year'),
            case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Dr', func.coalesce(model.lcy_as_of_balance, 0))], else_=0).label('dr_as_of_balance'),
            case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Dr', func.coalesce(model.lcy_as_of_prev_month, 0))], else_=0).label('dr_as_of_prev_month'),
            case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Dr', func.coalesce(model.lcy_as_of_prev_year, 0))], else_=0).label('dr_as_of_prev_year'),
            case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Dr', func.coalesce(model.lcy_current_month, 0))], else_=0).label('dr_current_month'),
            case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Dr', func.coalesce(model.lcy_current_year, 0))], else_=0).label('dr_current_year'),
            case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Cr', func.coalesce(model.lcy_as_of_balance, 0))], else_=0).label('cr_as_of_balance'),
            case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Cr', func.coalesce(model.lcy_as_of_prev_month, 0))], else_=0).label('cr_as_of_prev_month'),
            case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Cr', func.coalesce(model.lcy_as_of_prev_year, 0))], else_=0).label('cr_as_of_prev_year'),
            case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Cr', func.coalesce(model.lcy_current_month, 0))], else_=0).label('cr_current_month'),
            case([(TBL_CHART_OF_ACCOUNT.balance_side == 'Cr', func.coalesce(model.lcy_current_year, 0))], else_=0).label('cr_current_year'),
        ).\
        join(model, model.id == TBL_CHART_OF_ACCOUNT.id).\
        filter(model.branch_id.in_(accessible_branch)).\
        order_by(TBL_CHART_OF_ACCOUNT.id)
    
    if month != system_date.month and year != system_date.year:
        sub_gl_obj = sub_gl_obj.filter(model.year==year, model.month==month)
    
    if hide_zero_bal:
        sub_gl_obj = sub_gl_obj.filter(
            model.as_of_balance > 0,
            model.as_of_prev_month > 0,
            model.as_of_prev_year > 0,
            model.current_month > 0,
            model.current_year > 0
        )
        
    sub_gl_obj = sub_gl_obj.subquery()
    
    sum_dr_cr = db.query(
            func.sum(case([(sub_gl_obj.c.balance_side == 'Dr', func.coalesce(sub_gl_obj.c.dr_as_of_balance, 0))], else_=0)).label('dr_as_of_balance'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Dr', func.coalesce(sub_gl_obj.c.dr_as_of_prev_month, 0))], else_=0)).label('dr_as_of_prev_month'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Dr', func.coalesce(sub_gl_obj.c.dr_as_of_prev_year, 0))], else_=0)).label('dr_as_of_prev_year'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Dr', func.coalesce(sub_gl_obj.c.dr_current_month, 0))], else_=0)).label('dr_current_month'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Dr', func.coalesce(sub_gl_obj.c.dr_current_year, 0))], else_=0)).label('dr_current_year'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Cr', func.coalesce(sub_gl_obj.c.cr_as_of_balance, 0))], else_=0)).label('cr_as_of_balance'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Cr', func.coalesce(sub_gl_obj.c.cr_as_of_prev_month, 0))], else_=0)).label('cr_as_of_prev_month'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Cr', func.coalesce(sub_gl_obj.c.cr_as_of_prev_year, 0))], else_=0)).label('cr_as_of_prev_year'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Cr', func.coalesce(sub_gl_obj.c.cr_current_month, 0))], else_=0)).label('cr_current_month'),
            func.sum(case([(sub_gl_obj.c.balance_side == 'Cr', func.coalesce(sub_gl_obj.c.cr_current_year, 0))], else_=0)).label('cr_current_year')
        ).first()
    
    total = list(sum_dr_cr)
    
    list_zero = [0]
    debit_begining_balance = [total[1]] if total else list_zero
    credit_begining_balance = [total[6]] if total else list_zero
    debit_ending_balance = [total[0]] if total else list_zero
    credit_ending_balance = [total[5]] if total else list_zero
    
    list_total = [None] * 4 + debit_begining_balance + credit_begining_balance + [None] * 2 + debit_ending_balance + credit_ending_balance

    if hide_main_gl:
        combined = db.query(
                    sub_gl_obj.c.id,
                    sub_gl_obj.c.main_account,
                    sub_gl_obj.c.account_title,
                    sub_gl_obj.c.currency,
                    sub_gl_obj.c.balance_side,
                    func.to_char(sub_gl_obj.c.dr_as_of_balance, Format).label("dr_as_of_balance"),
                    func.to_char(sub_gl_obj.c.dr_as_of_prev_month, Format).label("dr_as_of_prev_month"),
                    func.to_char(sub_gl_obj.c.dr_as_of_prev_year, Format).label("dr_as_of_prev_year"),
                    func.to_char(sub_gl_obj.c.dr_current_month, Format).label("dr_current_month"),
                    func.to_char(sub_gl_obj.c.dr_current_year, Format).label("dr_current_year"),
                    func.to_char(sub_gl_obj.c.cr_as_of_balance, Format).label("cr_as_of_balance"),
                    func.to_char(sub_gl_obj.c.cr_as_of_prev_month, Format).label("cr_as_of_prev_month"),
                    func.to_char(sub_gl_obj.c.cr_as_of_prev_year, Format).label("cr_as_of_prev_year"),
                    func.to_char(sub_gl_obj.c.cr_current_month, Format).label("cr_current_month"),
                    func.to_char(sub_gl_obj.c.cr_current_year, Format).label("cr_current_year"),
                ).order_by(sub_gl_obj.c.id)
        
    else:
        combined = db.query(
            main_gl_obj.c.id,
            main_gl_obj.c.main_account,
            main_gl_obj.c.account_title,
            main_gl_obj.c.currency,
            main_gl_obj.c.balance_side,
            func.to_char(main_gl_obj.c.dr_as_of_balance, Format).label("dr_as_of_balance"),
            func.to_char(main_gl_obj.c.dr_as_of_prev_month, Format).label("dr_as_of_prev_month"),
            func.to_char(main_gl_obj.c.dr_as_of_prev_year, Format).label("dr_as_of_prev_year"),
            func.to_char(main_gl_obj.c.dr_current_month, Format).label("dr_current_month"),
            func.to_char(main_gl_obj.c.dr_current_year, Format).label("dr_current_year"),
            func.to_char(main_gl_obj.c.cr_as_of_balance, Format).label("cr_as_of_balance"),
            func.to_char(main_gl_obj.c.cr_as_of_prev_month, Format).label("cr_as_of_prev_month"),
            func.to_char(main_gl_obj.c.cr_as_of_prev_year, Format).label("cr_as_of_prev_year"),
            func.to_char(main_gl_obj.c.cr_current_month, Format).label("cr_current_month"),
            func.to_char(main_gl_obj.c.cr_current_year, Format).label("cr_current_year"),
        ).\
        union(
            db.query(
                sub_gl_obj.c.id,
                sub_gl_obj.c.main_account,
                sub_gl_obj.c.account_title,
                sub_gl_obj.c.currency,
                sub_gl_obj.c.balance_side,
                func.to_char(sub_gl_obj.c.dr_as_of_balance, Format).label("dr_as_of_balance"),
                func.to_char(sub_gl_obj.c.dr_as_of_prev_month, Format).label("dr_as_of_prev_month"),
                func.to_char(sub_gl_obj.c.dr_as_of_prev_year, Format).label("dr_as_of_prev_year"),
                func.to_char(sub_gl_obj.c.dr_current_month, Format).label("dr_current_month"),
                func.to_char(sub_gl_obj.c.dr_current_year, Format).label("dr_current_year"),
                func.to_char(sub_gl_obj.c.cr_as_of_balance, Format).label("cr_as_of_balance"),
                func.to_char(sub_gl_obj.c.cr_as_of_prev_month, Format).label("cr_as_of_prev_month"),
                func.to_char(sub_gl_obj.c.cr_as_of_prev_year, Format).label("cr_as_of_prev_year"),
                func.to_char(sub_gl_obj.c.cr_current_month, Format).label("cr_current_month"),
                func.to_char(sub_gl_obj.c.cr_current_year, Format).label("cr_current_year"),
            )
        )            
        combined = combined.order_by(main_gl_obj.c.id)

    result_obj = combined.all()
    
    excel_gen = ExcelGenerator("trial_balance.xlsx")
    
    # Add multiple sheets
    excel_gen.add_sheet("Trial Balance")

    # Set headers for "Sales"
    consol_bal_headers = [
        "Chart Of Account", "Account Title", "Currency", "Balance Site", "Debit Beginning Balance", 
        "Credit Beginning Balance", "Debit Movement Balance", "Credit Movement Balance",
        "Debit Ending Balance", "Credit Ending Balance"
    ]
    
    # Add dynamic data to "Inventory" using column mapping
    consol_bal_column_mapping = {
        "id" : "Chart Of Account",
        "account_title" : "Account Title", 
        "currency" : "Currency", 
        "balance_side" : "Balance Site", 
        "dr_as_of_prev_month" : "Debit Beginning Balance", 
        "cr_as_of_prev_month" : "Credit Beginning Balance", 
        "dr_current_month" : "Debit Movement Balance", 
        "cr_current_month" : "Credit Movement Balance",
        "dr_as_of_balance" : "Debit Ending Balance", 
        "cr_as_of_balance" : "Credit Ending Balance"
    }
    
    # Set title for the sheet
    excel_gen.set_title("Trial Balance", merge_range="A1:J1", sheet_name='Trial Balance')
    
    # Add headers    
    excel_gen.set_header(consol_bal_headers, sheet_name="Trial Balance")
    excel_gen.add_dynamic_rows(jsonable_encoder(result_obj), consol_bal_column_mapping, sheet_name="Trial Balance")

    # Add row for total by column
    excel_gen.add_custom_totals(list_total)
    
    # Or Get Excel file for API response (in-memory)
    excel_file = excel_gen.get_excel_file()

    # Return the Excel file as a streaming response
    return StreamingResponse(
        excel_file,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=trial_balance.xlsx"}
    )