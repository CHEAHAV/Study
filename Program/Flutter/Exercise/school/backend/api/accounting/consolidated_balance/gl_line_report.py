from api.accounting.account.models import TBL_ACCOUNT
from api.accounting.chart_of_account.models import TBL_CHART_OF_ACCOUNT
from api.accounting.gl_line_report.models import TBL_GL_LINE_REPORT, TBL_GL_LINE_REPORT_DETAIL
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
import re
from api.report_setting.models import TBL_REPORT_SETTING

class BalancePeriod(str, Enum):
    current_month = 'current_month'
    current_year = 'current_year'
    as_of_prev_month = 'as_of_prev_month'
    as_of_prev_year = 'as_of_prev_year'
    as_of_balance = 'as_of_balance'
    

@app.get("/api/v1/wb/view-gl-line-report", tags=['GL Line Report'])
async def view_gl_line_report(
    report_id: str = None,
    balance_period: BalancePeriod = BalancePeriod.as_of_balance,
    branches: str = None,
    year: int = None,
    month: int = None,
    lang: str = None,
    current_user: User = Depends(get_current_active_user),
):
    return gl_line_report(report_id, balance_period, branches, year, month, lang, current_user)

@app.get("/api/v1/wb/view-income-statement-report", tags=['GL Line Report'])
async def view_income_statement_report(
    balance_period: BalancePeriod = BalancePeriod.as_of_balance,
    branches: str = None,
    year: int = None,
    month: int = None,
    lang: str = None,
    current_user: User = Depends(get_current_active_user),
):
    report_setting = db.query(TBL_REPORT_SETTING).first()
        
    if report_setting:
        report_id = report_setting.income_statement
    else:
        report_id = None
        
    return gl_line_report(report_id, balance_period, branches, year, month, lang, current_user)

@app.get("/api/v1/wb/view-balance-sheet-report", tags=['GL Line Report'])
async def view_income_statement_report(
    balance_period: BalancePeriod = BalancePeriod.as_of_balance,
    branches: str = None,
    year: int = None,
    month: int = None,
    lang: str = None,
    current_user: User = Depends(get_current_active_user),
):
    report_setting = db.query(TBL_REPORT_SETTING).first()
        
    if report_setting:
        report_id = report_setting.balance_sheet
    else:
        report_id = None
        
    return gl_line_report(report_id, balance_period, branches, year, month, lang, current_user)
    
def gl_line_report(report_id, balance_period, branches, year, month, lang, current_user):
    try:
        # User permission
        if not core_lib.check_role_permission(current_user.id, 'ViewGLLineReport', 'VL'):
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
        
        
        glr_obj = db.query(TBL_GL_LINE_REPORT).filter(TBL_GL_LINE_REPORT.id == report_id).first()
        if not glr_obj:
            return response_msg(
                title='GL Line Report', 
                msg='Report not found', 
                code=404, 
                status=False, 
                error={}, 
                data={}
            )
            
        rd_obj = db.query(TBL_GL_LINE_REPORT_DETAIL).filter(TBL_GL_LINE_REPORT_DETAIL.parent_id == report_id).all()
        data   = get_line_report_data(model, accessible_branch, year, month, balance_period, rd_obj)
        result = [value for key, value in sorted(data.items())]
        
        return response_msg(
            title='GL Line Report Detail', 
            msg='Data retrieved successful', 
            code=200, 
            status=True, 
            error={}, 
            data={
                'list': jsonable_encoder(result),
                'report_title': jsonable_encoder({
                    'id':glr_obj.id,
                    'title':glr_obj.title,
                    'title_lc':glr_obj.title_lc,
                    'balance_period': balance_period,
                    'year': year,
                    'month': month
                }),
                'total': 1,
                'total_page': 1,
                'current_page': 1,
                'size': 1,
            }
        )
        
        
    except Exception as e:
        raise e
    finally:
        db.close()
        

@app.get("/api/v1/wb/view-gl-line-report/download_excel/", tags=['GL Line Report'])
async def download_view_gl_line_report(
    report_id: str = None,
    balance_period: BalancePeriod = BalancePeriod.as_of_balance,
    branches: str = None,
    year: int = None,
    month: int = None,
    lang: str = None,
    current_user: User = Depends(get_current_active_user),
):
    # User permission
    return download_gl_line_report(report_id, balance_period, branches, year, month, lang, current_user)

@app.get("/api/v1/wb/view-income-statement-report/download_excel/", tags=['GL Line Report'])
async def download_view_income_statement_report(
    balance_period: BalancePeriod = BalancePeriod.as_of_balance,
    branches: str = None,
    year: int = None,
    month: int = None,
    lang: str = None,
    current_user: User = Depends(get_current_active_user),
):
    # User permission
    report_setting = db.query(TBL_REPORT_SETTING).first()
        
    if report_setting:
        report_id = report_setting.income_statement
    else:
        report_id = None
        
    return download_gl_line_report(report_id, balance_period, branches, year, month, lang, current_user)


@app.get("/api/v1/wb/view-balance-sheet-report/download_excel/", tags=['GL Line Report'])
async def download_view_balance_sheet_report(
    balance_period: BalancePeriod = BalancePeriod.as_of_balance,
    branches: str = None,
    year: int = None,
    month: int = None,
    lang: str = None,
    current_user: User = Depends(get_current_active_user),
):
    # User permission
    report_setting = db.query(TBL_REPORT_SETTING).first()
        
    if report_setting:
        report_id = report_setting.balance_sheet
    else:
        report_id = None
        
    return download_gl_line_report(report_id, balance_period, branches, year, month, lang, current_user)
    
    
def download_gl_line_report(report_id, balance_period, branches, year, month, lang, current_user):
    if not core_lib.check_role_permission(current_user.id, 'ViewGLLineReport', 'VL'):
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

    glr_obj = db.query(TBL_GL_LINE_REPORT).filter(TBL_GL_LINE_REPORT.id == report_id).first()
    if not glr_obj:
        return response_msg(
            title='GL Line Report', 
            msg='Report not found', 
            code=404, 
            status=False, 
            error={}, 
            data={}
        )
        
    rd_obj = db.query(TBL_GL_LINE_REPORT_DETAIL).filter(TBL_GL_LINE_REPORT_DETAIL.parent_id == report_id).all()
    data = get_line_report_data(model, accessible_branch, year, month, balance_period, rd_obj)
    
    data = jsonable_encoder(data)
    list_data = []
    if data:
        list_data = list(data.values())
    
    print('list_data', list_data, data)
    excel_gen = ExcelGenerator("balance_sheet_report.xlsx")
    
    # Add multiple sheets
    excel_gen.add_sheet("Balance Sheet Report")
    
    balance_period_text = re.sub(r'_', ' ', balance_period.value).title()
    
    # Set headers for "Sales"
    consol_bal_headers = [
        "Description", balance_period_text
    ]
    
    # Add dynamic data to "Inventory" using column mapping
    consol_bal_column_mapping = {
        "description" : "Description",
        "value" : balance_period_text
    }
    
    # Set title for the sheet
    excel_gen.set_title(glr_obj.title, merge_range="A1:B1", sheet_name='Balance Sheet Report')
    
    # Add headers    
    excel_gen.set_header(consol_bal_headers, sheet_name="Balance Sheet Report")
    excel_gen.add_dynamic_rows(list_data, consol_bal_column_mapping, sheet_name="Balance Sheet Report")

    # Add row for total by column
    # excel_gen.add_custom_totals(list_total)
    
    # Or Get Excel file for API response (in-memory)
    excel_file = excel_gen.get_excel_file()

    # Return the Excel file as a streaming response
    return StreamingResponse(
        excel_file,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=balance_sheet_report.xlsx"}
    )
        
        
def get_line_report_data(model, accessible_branch, year, month, period, gl_rd_obj):
    data = get_gl_data(model, accessible_branch)
    line_data = {}
    
    for row in gl_rd_obj:
        value = 0
        if row.line_type == 'Detail':
            if '<<' in row.list_coa:
                LineData 	= row.list_coa.split('<<')
                Pointer     = LineData[1].split('.')
                system_date = str(helper.loadSystemDate(db))
                print(system_date,year , system_date[0:4] , month , system_date[5:7],'==',Pointer,Pointer[0].strip())
                if year == system_date[0:4] and month == system_date[5:7]:
                    obj = db.query(TBL_GL_LINE_REPORT_DETAIL).filter(TBL_GL_LINE_REPORT_DETAIL.parent_id == Pointer[0].strip()).all()
                    value = get_line_report_data(model, accessible_branch, year, month, 'current_month', obj).get(int(Pointer[1]), {}).get('value', 0)
                    value += get_line_detail_value(data, LineData[0], period)
                
            else:
                value = get_line_detail_value(data, row.list_coa, period)
            
        line_data.update({
            int(row.line_number) : {
                "line_number": row.line_number,
                "description": row.description,
                "tab_indent": row.tab_indent,
                "style": row.style,
                "color": row.color,
                "line_type": row.line_type,
                "list_coa": row.list_coa,
                "value": value,
            }
        })
        
            
    for x in [1,2]:
        for row in gl_rd_obj:
            if row.line_type in ['SubTotal', 'Header']:
                line_data 	=	get_sub_total_value(row.line_number, line_data)

    return line_data


def get_sub_total_value(line_number, data):
    value = 0
    LineInfo 		=	data.get(int(line_number),{})
    ListLineNumber 	=	LineInfo.get('list_coa','').split()

    if ListLineNumber:
        for l in ListLineNumber:
            Operator 	= -1 if '-' in l else 1 
            LineDict 	=	data.get(int(l.replace('-','')),{})
            value 		+=	LineDict.get('value', 0) * Operator

        LineInfo.update({'value': value})
        data.update({int(line_number):LineInfo})

    return data

def get_line_detail_value(data, list_coa, period):
    value = 0
    for coa in list_coa.split():
        operator = -1 if '-' in coa[0] else 1
        if operator == -1:
            coa  = coa[1:]
        # print('coa',period.value, coa,data.get(coa,{}), data.get(coa,{}).get("lcy_%s"%period.value, 0))
        value += data.get(coa,{}).get("%s"%period.value, 0) * operator
        
    return value

              
def get_gl_data(model, accessible_branch):
    
    main_gl_sq = db.query(
        TBL_CHART_OF_ACCOUNT.main_account.label('id'),
        TBL_CHART_OF_ACCOUNT.main_account,
        func.sum(model.lcy_as_of_balance).label('as_of_balance'),
        func.sum(model.lcy_as_of_prev_month).label('as_of_prev_month'),
        func.sum(model.lcy_as_of_prev_year).label('as_of_prev_year'),
        func.sum(model.lcy_current_month).label('current_month'),
        func.sum(model.lcy_current_year).label('current_year'),
    ).\
    join(model, model.id == TBL_CHART_OF_ACCOUNT.id).\
    group_by(
        TBL_CHART_OF_ACCOUNT.main_account,
    ).\
    filter(model.branch_id.in_(accessible_branch)).all()
    
    data = {}
    
    for row in main_gl_sq:
        data[row.id] = {
            'as_of_balance': row.as_of_balance,
            'as_of_prev_month': row.as_of_prev_month,
            'as_of_prev_year': row.as_of_prev_year,
            'current_month': row.current_month,
            'current_year': row.current_year,
        }   
        
    sub_gl_sq = db.query(
        TBL_CHART_OF_ACCOUNT.id,
        func.sum(model.lcy_as_of_balance).label('as_of_balance'),
        func.sum(model.lcy_as_of_prev_month).label('as_of_prev_month'),
        func.sum(model.lcy_as_of_prev_year).label('as_of_prev_year'),
        func.sum(model.lcy_current_month).label('current_month'),
        func.sum(model.lcy_current_year).label('current_year'),
    ).\
    join(model, model.id == TBL_CHART_OF_ACCOUNT.id).\
    group_by(
        TBL_CHART_OF_ACCOUNT.id,
    ).\
    filter(model.branch_id.in_(accessible_branch)).all()
    
    for row in sub_gl_sq:
        data[row.id] = {
            'as_of_balance': row.as_of_balance,
            'as_of_prev_month': row.as_of_prev_month,
            'as_of_prev_year': row.as_of_prev_year,
            'current_month': row.current_month,
            'current_year': row.current_year,
        }
    
    return data