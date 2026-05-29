from api.accounting.consolidated_balance.models import TBL_DAILY_COA_BALANCE, TBL_JOURNAL
from core.crud_api import *
import lib.helper as helper
from api.accounting.chart_of_account.models import TBL_CHART_OF_ACCOUNT
import pandas               as pd
import lib.date_tool     as dt
from core.db            import engine
from fastapi.responses import StreamingResponse, HTMLResponse
from lib.excel_generator import ExcelGenerator
from lib.render_api import response_msg
from sqlalchemy import case, func

@app.get("/api/v1/wb/view-coa-balance-movement", tags=['GL Balance'])
async def view_coa_balance_movement(
    branches: str = None,
    start_date: str = None,
    end_date: str = None,
    page: int = 1,
    size: int = 10,
    lang: str = "",
    rounding: bool = False,
    current_user: User = Depends(get_current_active_user),
):
    lang = lang or current_user.language

    # User permission
    if not core_lib.check_role_permission(current_user.id, 'ConsolidatedBalance', 'VL'):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=core_lib.getLang('permission_denied', lang=current_user.language)
        )

    branches = branches.split(',') if branches else [current_user.working_branch]
    format_string = "{:,.2f}" if rounding else "{:,.9f}"
    access_branches = current_user.access_branches.split(',')
    accessible_branch = [x for x in branches if x in access_branches]
    date_obj = dt.DATE_TOOL(db)

    system_date = helper.loadSystemDate(db)
    start_date = start_date or system_date
    start_date = date_obj.getPreviousDate(start_date, 1)
    end_date = end_date or system_date
    
    tbl_coa = TBL_CHART_OF_ACCOUNT
    tbl_journal = TBL_JOURNAL
  
    # Get main data
    main_obj = db.query(
        tbl_coa.id.label('coa'),
        tbl_coa.account_title.label('title'),
        tbl_coa.balance_side,
        tbl_journal.debit_credit,
        tbl_journal.branch_id.label('branch'),
        tbl_coa.currency,
        func.count(tbl_journal.id).label('journal_count'),
        func.sum(tbl_journal.amount).label('movement_balance')
    ).outerjoin(tbl_journal, tbl_journal.chart_of_account == tbl_coa.id).\
    filter(
        tbl_journal.branch_id.in_(accessible_branch),
        tbl_journal.transaction_date >= start_date,
        tbl_journal.transaction_date <= end_date
    ).group_by(
        tbl_coa.id, tbl_journal.branch_id, tbl_coa.currency, tbl_journal.debit_credit
    ).order_by(
        tbl_journal.branch_id, tbl_coa.id
    )
    
    # Execute query
    main_data = main_obj.all()

    # Adjust the debit/credit logic
    main_data = [
        {**item._asdict(), 'movement_balance': (item.movement_balance if item.balance_side == item.debit_credit else -item.movement_balance)}
        for item in main_data
    ]

    # Group data by COA and balance side
    grouped_data = {}
    for item in main_data:
        coa_key = (item['coa'], item['balance_side'])
        if coa_key not in grouped_data:
            grouped_data[coa_key] = item
        else:
            grouped_data[coa_key]['movement_balance'] += item['movement_balance']
    
    # Convert to list for DataFrame
    main_df = pd.DataFrame(list(grouped_data.values()))

    # Get beginning balance
    tbl_balance = TBL_DAILY_COA_BALANCE
    begin_obj = db.query(
        tbl_balance.chart_of_account.label('coa'),
        tbl_balance.system_date.label('beginning_date'),
        tbl_balance.amount.label('beginning_balance'),
    ).filter(
        tbl_balance.branch_id.in_(accessible_branch),
        tbl_balance.system_date <= start_date,
    ).order_by(tbl_balance.system_date.desc())
    
    begin_data = pd.read_sql(begin_obj.statement, engine)
    begin_data = begin_data.sort_values('beginning_date', ascending=False).groupby('coa', as_index=False).first()

    # Join with main data
    if not main_df.empty:
        main_df = main_df.merge(begin_data[['coa', 'beginning_balance']], how='left', on='coa')
    else:
        columns = [
            'coa', 'title', 'balance_side', 'branch', 
            'beginning_balance', 'movement_balance', 'ending_balance'
        ]
        # Create an empty DataFrame
        main_df = pd.DataFrame(columns=columns)

    # Calculate ending balance
    # main_df['ending_balance'] = main_df['beginning_balance'].fillna(0) + main_df['movement_balance'].fillna(0)
    main_df['beginning_balance'] = main_df['beginning_balance'].fillna(0).astype(float)
    main_df['movement_balance'] = main_df['movement_balance'].fillna(0).astype(float)
    main_df['ending_balance'] = main_df['beginning_balance'] + main_df['movement_balance']

    # Format values
    main_df[['beginning_balance', 'movement_balance', 'ending_balance']] = main_df[['beginning_balance', 'movement_balance', 'ending_balance']].applymap(
        lambda x: format_string.format(x) if isinstance(x, (float, int)) else x
    )
    main_df = main_df.fillna('').astype(str)
    # Paginate the results
    total_record = len(main_df)
    paginated_df = main_df[(page - 1) * size: page * size]
    total_page = math.ceil(total_record / size)
    
    return response_msg(
        status = True,
        code   = 200,
        title  = 'COA Balance Movement',
        msg    = 'Data retrieved successful',
        error  = {},
        data   = {
            'coa_balance_movement': paginated_df.to_dict('records'),
            'total'               : total_record,
            'total_page'          : total_page,
            'current_page'        : page,
            'size'                : size,
        }
    )

@app.get("/api/v1/wb/view-coa-balance-movement/download_excel", tags=['GL Balance'])
async def download_coa_balance_movement_excel(
    branches: str = None,
    start_date: str = None,
    end_date: str = None,
    rounding: bool = False,
    current_user: User = Depends(get_current_active_user),
):
    lang = current_user.language
    branches = branches.split(',') if branches else [current_user.working_branch]
    format_string = "{:,.2f}" if rounding else "{:,.9f}"
    access_branches = current_user.access_branches.split(',')
    accessible_branch = [x for x in branches if x in access_branches]
    date_obj = dt.DATE_TOOL(db)

    system_date = helper.loadSystemDate(db)
    start_date = start_date or system_date
    start_date = date_obj.getPreviousDate(start_date, 1)
    end_date = end_date or system_date

    tbl_coa = TBL_CHART_OF_ACCOUNT
    tbl_journal = TBL_JOURNAL

    # Get main data
    main_obj = db.query(
        tbl_coa.id.label('coa'),
        tbl_coa.account_title.label('title'),
        tbl_coa.balance_side,
        tbl_journal.debit_credit,
        tbl_journal.branch_id.label('branch'),
        tbl_coa.currency,
        func.sum(tbl_journal.amount).label('movement_balance')
    ).outerjoin(tbl_journal, tbl_journal.chart_of_account == tbl_coa.id).\
    filter(
        tbl_journal.branch_id.in_(accessible_branch),
        tbl_journal.transaction_date >= start_date,
        tbl_journal.transaction_date <= end_date
    ).group_by(
        tbl_coa.id, tbl_journal.branch_id, tbl_coa.currency, tbl_journal.debit_credit
    ).order_by(
        tbl_journal.branch_id, tbl_coa.id
    )
    
    # Execute query and adjust debit/credit logic
    main_data = main_obj.all()
    main_data = [
        {**item._asdict(), 'movement_balance': (item.movement_balance if item.balance_side == item.debit_credit else -item.movement_balance)}
        for item in main_data
    ]

    # Group data by COA and balance side
    grouped_data = {}
    for item in main_data:
        coa_key = (item['coa'], item['balance_side'])
        if coa_key not in grouped_data:
            grouped_data[coa_key] = item
        else:
            grouped_data[coa_key]['movement_balance'] += item['movement_balance']
    
    main_df = pd.DataFrame(list(grouped_data.values()))

    # Get beginning balance
    tbl_balance = TBL_DAILY_COA_BALANCE
    begin_obj = db.query(
        tbl_balance.chart_of_account.label('coa'),
        tbl_balance.system_date.label('beginning_date'),
        tbl_balance.amount.label('beginning_balance'),
    ).filter(
        tbl_balance.branch_id.in_(accessible_branch),
        tbl_balance.system_date <= start_date,
    ).order_by(tbl_balance.system_date.desc())
    
    begin_data = pd.read_sql(begin_obj.statement, engine)
    begin_data = begin_data.sort_values('beginning_date', ascending=False).groupby('coa', as_index=False).first()

    if not main_df.empty:
        main_df = main_df.merge(begin_data[['coa', 'beginning_balance']], how='left', on='coa')
    else:
        columns = [
            'coa', 'title', 'balance_side', 'branch', 
            'beginning_balance', 'movement_balance', 'ending_balance'
        ]
        # Create an empty DataFrame
        main_df = pd.DataFrame(columns=columns)

    # main_df['ending_balance'] = main_df['beginning_balance'].fillna(0) + main_df['movement_balance'].fillna(0)
    main_df['beginning_balance'] = main_df['beginning_balance'].fillna(0).astype(float)
    main_df['movement_balance'] = main_df['movement_balance'].fillna(0).astype(float)
    main_df['ending_balance'] = main_df['beginning_balance'] + main_df['movement_balance']

    # Format columns
    main_df[['beginning_balance', 'movement_balance', 'ending_balance']] = main_df[['beginning_balance', 'movement_balance', 'ending_balance']].applymap(
        lambda x: format_string.format(x) if isinstance(x, (float, int)) else x
    )
    main_df = main_df.fillna('').astype(str)
    # Generate Excel file
    excel_gen = ExcelGenerator("coa_balance_movement.xlsx")
    excel_gen.add_sheet("COA Balance Movement")
    excel_gen.set_title("COA Balance Movement", merge_range="A1:F1", sheet_name='COA Balance Movement')

    # Add headers
    headers = ["COA", "Account Title", "Balance Side", "Branch", "Movement Balance", "Beginning Balance", "Ending Balance"]
    excel_gen.set_header(headers, sheet_name="COA Balance Movement")

    # Add dynamic rows
    column_mapping = {
        "coa": "COA", 
        "title": "Account Title", 
        "balance_side": "Balance Side", 
        "branch": "Branch", 
        "beginning_balance": "Beginning Balance", 
        "movement_balance": "Movement Balance", 
        "ending_balance": "Ending Balance"
    }

    excel_gen.add_dynamic_rows(main_df.to_dict('records'), column_mapping, sheet_name="COA Balance Movement")

    excel_file = excel_gen.get_excel_file()

    return StreamingResponse(
        excel_file,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=coa_balance_movement.xlsx"}
    )
