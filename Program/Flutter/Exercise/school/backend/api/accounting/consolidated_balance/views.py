from api.accounting.chart_of_account.models import TBL_CHART_OF_ACCOUNT
from api.branch.models import TBL_BRANCH
from api.company.models import TBL_COMPANY
from api.warehouse.models import TBL_WAREHOUSE
from fastapi.responses import StreamingResponse, HTMLResponse
from lib.excel_generator import ExcelGenerator
from lib.render_api import response_msg
from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *
import lib.helper as helper
from .trial_balance import *
from .general_ledger import *
from .general_ledger_detail import *
from .journal_listing import *
from .account_transaction import *
from .coa_balance_movement import *
from .gl_line_report import *
from  config            import BASE_DIR
from core.lib           import render_address
from weasyprint         import HTML
from io                 import BytesIO
from core.db            import engine
import lib.upload_lib       as img_tool
import lib.currency_lib     as cl
import pandas               as pd

import os
from fastapi.responses import StreamingResponse
from io import BytesIO
import openpyxl


# Custom route for import file
@app.get("/api/v1/wb/view-consolidated-balance", tags=['Consolidated Balance'])
async def view_consolidated_balance(
    branches: str = None,
    year: int = None,
    month: int = None,
    page: int = 1,
    size: int = 10,
    lang: str = "",
    rounding: bool = False,
    current_user: User = Depends(get_current_active_user),
):
    try:
        lang = lang if lang else current_user.language
        # User permission
        if not core_lib.check_role_permission(current_user.id, 'ConsolidatedBalance', 'VL'):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=core_lib.getLang(
                    'permission_denied', lang=current_user.language)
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
            
        obj     =   db.query(
                        model.id,
                        TBL_CHART_OF_ACCOUNT.account_title,
                        model.currency,
                        model.balance_side,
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
                    join(TBL_BRANCH, TBL_BRANCH.id == model.branch_id).\
                    join(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id == model.id).\
                    order_by(model.branch_id, TBL_CHART_OF_ACCOUNT.id).\
                    filter(model.branch_id.in_(accessible_branch))
                    
        r_obj   =   db.query(
                        model.id,
                        TBL_CHART_OF_ACCOUNT.account_title,
                        model.currency,
                        model.balance_side,
                        model.branch_id,
                        func.to_char(model.as_of_balance, Format).label('as_of_balance'),
                        func.to_char(model.as_of_prev_month, Format).label('as_of_prev_month'),
                        func.to_char(model.as_of_prev_year, Format).label('as_of_prev_year'),
                        func.to_char(model.current_month, Format).label('current_month'),
                        func.to_char(model.current_year, Format).label('current_year'),
                        func.to_char(model.lcy_as_of_balance, Format).label('lcy_as_of_balance'),
                        func.to_char(model.lcy_as_of_prev_month, Format).label('lcy_as_of_prev_month'),
                        func.to_char(model.lcy_as_of_prev_year, Format).label('lcy_as_of_prev_year'),
                        func.to_char(model.lcy_current_month, Format).label('lcy_current_month'),
                        func.to_char(model.lcy_current_year, Format).label('lcy_current_year'),
                    ).\
                    join(TBL_BRANCH, TBL_BRANCH.id == model.branch_id).\
                    join(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id == model.id).\
                    order_by(model.branch_id, TBL_CHART_OF_ACCOUNT.id).\
                    filter(model.branch_id.in_(accessible_branch))
                    
        if month != system_date.month or year != system_date.year:
            obj   = obj.filter(model.year == year, model.month == month)
            r_obj = db.query(
                        model.id,
                        TBL_CHART_OF_ACCOUNT.account_title,
                        model.currency,
                        model.balance_side,
                        model.branch_id,
                        func.to_char(model.as_of_balance, Format).label('as_of_balance'),
                        func.to_char(model.as_of_prev_month, Format).label('as_of_prev_month'),
                        func.to_char(model.as_of_prev_year, Format).label('as_of_prev_year'),
                        func.to_char(model.current_month, Format).label('current_month'),
                        func.to_char(model.current_year, Format).label('current_year'),
                        func.to_char(model.lcy_as_of_balance, Format).label('lcy_as_of_balance'),
                        func.to_char(model.lcy_as_of_prev_month, Format).label('lcy_as_of_prev_month'),
                        func.to_char(model.lcy_as_of_prev_year, Format).label('lcy_as_of_prev_year'),
                        func.to_char(model.lcy_current_month, Format).label('lcy_current_month'),
                        func.to_char(model.lcy_current_year, Format).label('lcy_current_year'),
                        model.year,
                        model.month
                    ).\
                    join(TBL_BRANCH, TBL_BRANCH.id == model.branch_id).\
                    join(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id == model.id).\
                    order_by(model.branch_id, TBL_CHART_OF_ACCOUNT.id).\
                    filter(model.branch_id.in_(accessible_branch)).\
                    filter(model.year == year, model.month == month)
                    
            
        s_obj = obj.subquery()
        dr_minus_cr = db.query(
            func.to_char(func.sum(case([(s_obj.c.balance_side == 'Dr', s_obj.c.lcy_as_of_balance)], else_=-s_obj.c.lcy_as_of_balance)), Format).label('lcy_as_of_balance'),
            func.to_char(func.sum(case([(s_obj.c.balance_side == 'Dr', s_obj.c.lcy_as_of_prev_month)], else_=-s_obj.c.lcy_as_of_prev_month)), Format).label('lcy_as_of_prev_month'),
            func.to_char(func.sum(case([(s_obj.c.balance_side == 'Dr', s_obj.c.lcy_as_of_prev_year)], else_=-s_obj.c.lcy_as_of_prev_year)), Format).label('lcy_as_of_prev_year'),
            func.to_char(func.sum(case([(s_obj.c.balance_side == 'Dr', s_obj.c.lcy_current_month)], else_=-s_obj.c.lcy_current_month)), Format).label('lcy_current_month'),
            func.to_char(func.sum(case([(s_obj.c.balance_side == 'Dr', s_obj.c.lcy_current_year)], else_=-s_obj.c.lcy_current_year)), Format).label('lcy_current_year'),
        ).\
        first()
        
        total = r_obj.count()
        r_obj = r_obj.offset((page - 1) * size).limit(size)
        total_page = math.ceil(total / size)
        
        return response_msg(
            status = True,
            code   = 200,
            title  = 'Consolidated Balance',
            msg    = 'Data retrieved successful',
            error  = {},
            data   = {
                'consolidated_balance': jsonable_encoder(r_obj.all()),
                'total_lcy_balance'   : jsonable_encoder( dr_minus_cr),
                'total'               : total,
                'total_page'          : total_page,
                'current_page'        : page,
                'size'                : size,
            }
        )
            
    except Exception as e:
        logger.error(e)
        raise e
    
    finally:
        db.close()


@app.get('/api/v1/get-journal-voucher/', tags=['Journal Voucher'])
async def get_journal_voucher(
    current_user: Annotated[User, Depends(get_current_active_user)],
    id:str,
    preview: bool = Query(default=False)
):
  main_table = TBL_JOURNAL

  # Get company profile
  branch = current_user.working_branch
  company_obj = db.query(
      TBL_COMPANY.id,
      TBL_COMPANY.name,
      func.concat('Company/', TBL_COMPANY.logo).label('image')
    ).\
    filter_by(branch_id=branch). \
    first()
  company_data = jsonable_encoder(company_obj) if company_obj else {}

  branch_obj = db.query(
      TBL_BRANCH.id,
      TBL_BRANCH.name,
      func.concat('Branch/', TBL_BRANCH.image).label('image')
    ) \
    .filter(TBL_BRANCH.id==current_user.working_branch) \
    .first()
      
  branch_data = jsonable_encoder(branch_obj) if branch_obj else {}
  
  if branch == 'HO' or branch == 'HQ':
    company_data = company_data
  else:
    company_data = branch_data

  main_obj = db.query(main_table.currency, main_table.transaction_date).filter(main_table.operation_id == id).first()
  master_data = jsonable_encoder(main_obj) if main_obj else {}

  # Get sub data for table (detail)
  jn_obj = db.query(
          main_table.chart_of_account,
          TBL_CHART_OF_ACCOUNT.description,
          case([(main_table.debit_credit == 'Dr', main_table.amount)],else_= 0).label('dr_amount'),
          case([(main_table.debit_credit == 'Cr', main_table.amount)],else_= 0).label('cr_amount')
      ).outerjoin(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id == main_table.chart_of_account)\
  .filter(main_table.operation_id == id)
  detail_list = jsonable_encoder(jn_obj.all())

  master_data.update({"id":id})

  html_content = render_jn_voucher_file(
    company_data=company_data, 
    master_data=master_data, 
    detail_data=detail_list)
  if preview:
    # Return HTML content for preview
    return HTMLResponse(content=html_content, status_code=200)

  else:
    # Convert HTML to PDF
    pdf_file = HTML(string=html_content).write_pdf()

    # Return the PDF as a StreamingResponse
    return StreamingResponse(
        BytesIO(pdf_file), 
        media_type="application/pdf", 
        headers={"Content-Disposition": f"attachment;filename=journal_voucher_{time.strftime('%Y%m%d%H%M%S')}.pdf"}
    )

def render_jn_voucher_file(
    company_data: dict = {}, 
    master_data: dict = {}, 
    detail_data: list = []
  ):

    # Get image
    image_name = company_data.get('image')
    base64_encoded_image = img_tool.get_base64_image(file_name=image_name, full_path=True)

    calibri_font = os.path.join(BASE_DIR, "static/fonts/Calibri.ttf")
    calibri_bold_font = os.path.join(BASE_DIR, "static/fonts/Calibrib.ttf")

    html_content = """
    <!DOCTYPE html>
    <html lang="km">
    <head>
        <meta charset="UTF-8">
        <style>
            @page {
                size: A4 portrait;
                margin: 1cm;
            }"""
    html_content += f"""
    @font-face {{
          font-family: 'Calibri';
          src: url('file://{calibri_font}') format('truetype');
      }}
      """
    html_content += f"""
    @font-face {{
          font-family: 'Calibri';
          src: url('file://{calibri_bold_font}') format('truetype');
          font-weight:bold;
      }}
      """
    html_content += """
            @font-face {
                font-family: 'Arial';
            }
            @font-face {
                font-family: 'KhmerOS';
            }
            body {
                font-family: "Calibri", Arial, sans-serif;
                font-size: 11px;
            }
            .none-table { width: 100%;}

            .flex-container {
                display: flex;
                justify-content: space-between;
            }

            .flex-container > div {         
                margin: 0px;
                line-height: 25px;
                font-size: 11px;
            }

            .line-bottom{
                border-bottom: 1px dotted #808080;
                display: inline-block;
                user-select: all; 
                cursor: pointer;
            }

            .normal-block{
                width: 110px;
                display: inline-block;
            }

            .table { width: 100%; border:1px solid gray;border-collapse: collapse;}
            .table-bordered { border: 1px solid gray;}
            .table-bordered td { border: 1px solid gray; padding: 4px 5px 4px 5px;}
            .table-bordered th { text-align: center; border: 1px solid gray; padding: 4px 5px 4px 5px;}
            .cell-hili {
                background: #c0bfbf;
                font-weight:bold;
            }
            .title { 
                    margin: 0;
                    text-align: center;
            }

            #logo{
                max-width: 120px !important; 
            }

            .startText{
                padding-left: 5px;
            }

            .endText{
                padding-right: 5px;
            }

            .inner-td{
                text-align: center; line-height: 10px;
            }

            .info {
                height: 120px;
                vertical-align: top;
                line-height: 10px;
            }     

            .checkbox {
              width:9px;
              height:9px;
              border: 1px solid #000;
              display: inline-block;
            }

            .cus-div{
              width: 100%;
              margin: 0px;
              font-size: 11px;
            }

            /* This is what simulates a checkmark icon */
            .checkbox.checked:after {
              content: '';
              display: block;
              width: 3px;
              height: 5px;
              
              /* "Center" the checkmark */
              position:relative;
              top:0px;
              left:2px;
              
              border: solid #000;
              border-width: 0 2px 2px 0;
              transform: rotate(45deg);
            }

            #A4 {
                background: white;
                display: block;
                margin: 0 auto;
                margin-bottom: 0.5cm;
                box-shadow: 0 0 0.5cm rgba(0,0,0,0.5);
                padding: 30px;
            }
            div[size="A4"] {
                width: 21cm;
                max-height: 100%;
            }
            
        </style>
    </head>
    """ + f"""
    <body>
      <!-- <div size="A4" id="A4"> -->
      <div style="border: 1px solid gray; border-bottom: 0;">
      <div class="flex-container">
          <div>
              <img id="logo" src="data:image/png;base64,{base64_encoded_image}">
              
              <div style="padding: 0 0 0 5px;">
                  <td  style="width:30%">DATE</td>
                  <td>: <span class="line-bottom" style="width: 100px; text-align:center;"> {master_data.get('transaction_date','')} </span> </td>
              </div>
          </div>
          <div style="align-self: end;">
              <p>
                 JV : <span class="line-bottom" style="width: 215px; text-align:center;"> {master_data.get('id','')} </span>
              </p>
              <h2 class="title" style="font-size:16px;">JOURNAL VOUCHER</h2>

              <table class="none-table">
                  <tr>
                      <td  style="width:30%">CURRENCY:</td>
                      <td>
                        <div class="checkbox { "checked" if master_data.get('currency', '') == 'USD' else '' }"></div> USD | 
                        <div class="checkbox { "checked" if master_data.get('currency', '') == 'KHR' else '' }"></div> KHR | 
                        <div class="checkbox { "checked" if master_data.get('currency', '') == 'THB' else '' }"></div> THB
                      </td>
                  </tr>
              </table>
          </div>  
      </div>

      <!-- Table Section -->
      <div style="height:10px;"></div>
      </div>
      <div class="cus-div">
          <div style="width:100%;">
              <table class="table table-bordered" border="1">
                  <thead>
                      <tr>
                          <th style="width:3%;" class='cell-hili'>No.</th>
                          <th style="width:15%;" class='cell-hili'>GL Code</th>
                          <th class='cell-hili'>Description</th>
                          <th style="width:18%;" class='cell-hili'>Dr.</th>
                          <th style="width:18%;" class='cell-hili'>Cr.</th>
                      </tr>
                  </thead>
                  <tbody>"""

    count = 0
    dr_amount = 0
    cr_amount = 0
    currency = master_data.get('currency') if master_data.get('currency') else 'USD'
    for item in detail_data:
        count += 1
        html_content += '<tr>'
        html_content += f'<td style="text-align:center;">{count}</td>'
        html_content += f'<td style="text-align:center;">{item["chart_of_account"]}</td>'
        html_content += f'<td >{item["description"]}</td>'
        html_content += f'<td class="endText" style="text-align:right;">{cl.formatCurrency(amount=item["dr_amount"],currency=currency)}</td>'
        html_content += f'<td class="endText" style="text-align:right;">{cl.formatCurrency(amount=item["cr_amount"],currency=currency)}</td>'
        html_content += '</tr>'

        dr_amount += float(item["dr_amount"])
        cr_amount += float(item["cr_amount"])
    
    if not detail_data:
        html_content += '<tr style="height: 20px;">'
        html_content += f'<td></td>'
        html_content += f'<td></td>'
        html_content += f'<td></td>'
        html_content += f'<td></td>'
        html_content += f'<td></td>'
        html_content += '</tr>'

    html_content += f"""
                  </tbody>
                  <tfoot>
                      <tr>
                          <td class='cell-hili startText' colspan="3"> TOTAL:</td>
                          <td class='cell-hili endText' style="text-align:right;"> {cl.formatCurrency(amount=dr_amount,currency=currency)} </td>
                          <td class='cell-hili endText' style="text-align:right;"> {cl.formatCurrency(amount=cr_amount,currency=currency)} </td>
                      </tr>
                  </tfoot>
              </table>


              <table class="table">
                  <tr style="height: 10px;">
                      <td style="width: 33%;"> </td>
                      <td style="width: 34%;"> </td>
                      <td style="width: 33%;"> </td>
                  </tr>
                  <tr>
                      <td class="inner-td">
                          <p>Prepared By:</p>
                          
                          <p style="padding-top: 50px;"></p>
                          <span class="line-bottom" style="width: 150px;">  </span>
                          <p></p>

                      </td>
                      <td class="inner-td">
                          <p>Checked By:</p>
                          
                          <p style="padding-top: 50px;"></p>
                          <span class="line-bottom" style="width: 150px;">  </span>
                          <p></p>

                      </td>
                      <td class="inner-td">
                          <p>Approved By:</p>
                          
                          <p style="padding-top: 50px;"></p>
                          <span class="line-bottom" style="width: 150px;">  </span>
                          <p></p>

                      </td>
                  </tr>
              </table>
          </div>
      </div>    
      <!-- </div>    -->
    </body>
    </html>

    """
    return html_content


@app.get("/api/v1/wb/view-consolidated-balance/download_excel/", tags=['Consolidated Balance'])
def consolidate_bal_download_excel(
    branches: str = None,
    year: int = None,
    month: int = None,
    lang: str = "",
    rounding: bool = False,
    current_user: User = Depends(get_current_active_user),
):
    
    lang = lang if lang else current_user.language
    # User permission
    if not core_lib.check_role_permission(current_user.id, 'ConsolidatedBalance', 'VL'):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=core_lib.getLang(
                'permission_denied', lang=current_user.language)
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
        
    obj     =   db.query(
                    model.id,
                    TBL_CHART_OF_ACCOUNT.account_title,
                    model.balance_side,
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
                join(TBL_BRANCH, TBL_BRANCH.id == model.branch_id).\
                join(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id == model.id).\
                order_by(model.branch_id, TBL_CHART_OF_ACCOUNT.id).\
                filter(model.branch_id.in_(accessible_branch))
                
    r_obj   =   db.query(
                    model.id,
                    TBL_CHART_OF_ACCOUNT.account_title,
                    model.balance_side,
                    model.branch_id,
                    func.to_char(model.as_of_balance, Format).label('as_of_balance'),
                    func.to_char(model.as_of_prev_month, Format).label('as_of_prev_month'),
                    func.to_char(model.as_of_prev_year, Format).label('as_of_prev_year'),
                    func.to_char(model.current_month, Format).label('current_month'),
                    func.to_char(model.current_year, Format).label('current_year'),
                    func.to_char(model.lcy_as_of_balance, Format).label('lcy_as_of_balance'),
                    func.to_char(model.lcy_as_of_prev_month, Format).label('lcy_as_of_prev_month'),
                    func.to_char(model.lcy_as_of_prev_year, Format).label('lcy_as_of_prev_year'),
                    func.to_char(model.lcy_current_month, Format).label('lcy_current_month'),
                    func.to_char(model.lcy_current_year, Format).label('lcy_current_year'),
                ).\
                join(TBL_BRANCH, TBL_BRANCH.id == model.branch_id).\
                join(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id == model.id).\
                order_by(model.branch_id, TBL_CHART_OF_ACCOUNT.id).\
                filter(model.branch_id.in_(accessible_branch))
                
    if month != system_date.month or year != system_date.year:
        obj   = obj.filter(model.year == year, model.month == month)
        r_obj = r_obj.filter(model.year == year, model.month == month)
    
    s_obj = obj.subquery()
    dr_minus_cr = db.query(
        func.to_char(func.sum(case([(s_obj.c.balance_side == 'Dr', s_obj.c.lcy_as_of_balance)], else_=-s_obj.c.lcy_as_of_balance)), Format).label('lcy_as_of_balance'),
        func.to_char(func.sum(case([(s_obj.c.balance_side == 'Dr', s_obj.c.lcy_as_of_prev_month)], else_=-s_obj.c.lcy_as_of_prev_month)), Format).label('lcy_as_of_prev_month'),
        func.to_char(func.sum(case([(s_obj.c.balance_side == 'Dr', s_obj.c.lcy_as_of_prev_year)], else_=-s_obj.c.lcy_as_of_prev_year)), Format).label('lcy_as_of_prev_year'),
        func.to_char(func.sum(case([(s_obj.c.balance_side == 'Dr', s_obj.c.lcy_current_month)], else_=-s_obj.c.lcy_current_month)), Format).label('lcy_current_month'),
        func.to_char(func.sum(case([(s_obj.c.balance_side == 'Dr', s_obj.c.lcy_current_year)], else_=-s_obj.c.lcy_current_year)), Format).label('lcy_current_year'),
    ).\
    first()
    
    # print("dr_minus_cr", list(dr_minus_cr))
    total = list(dr_minus_cr)
    r_obj = r_obj.all()
    
    # print(jsonable_encoder(r_obj))
    
    excel_gen = ExcelGenerator("consolidated_balance.xlsx")

    # Add multiple sheets
    excel_gen.add_sheet("Consolidated Balance")

    # Set headers for "Sales"
    consol_bal_headers = [
        "ID", "Account Title", "Balance Side", "Branch", "As Of Balance", "As Of Prev Month",
        "As Of Prev Year", "Current Month", "Current Year", "LCY As Of Balance", "LCY As Of Prev Month",
        "LCY As Of Prev Year", "LCY Current Month", "LCY Current Year"
    ]
    
    # Add dynamic data to "Inventory" using column mapping
    consol_bal_column_mapping = {
        "id": "ID", 
        "account_title": "Account Title", 
        "balance_side": "Balance Side",
        "branch_id": "Branch", 
        "as_of_balance": "As Of Balance", 
        "as_of_prev_month": "As Of Prev Month",
        "as_of_prev_year": "As Of Prev Year", 
        "current_month": "Current Month", 
        "current_year": "Current Year", 
        "lcy_as_of_balance": "LCY As Of Balance", 
        "lcy_as_of_prev_month": "LCY As Of Prev Month",
        "lcy_as_of_prev_year": "LCY As Of Prev Year", 
        "lcy_current_month": "LCY Current Month", 
        "lcy_current_year": "LCY Current Year"
    }
    
    # Set title for the sheet
    excel_gen.set_title("Consolidated Balance", merge_range="A1:N1", sheet_name='Consolidated Balance')
    
    # Add headers    
    excel_gen.set_header(consol_bal_headers, sheet_name="Consolidated Balance")
    
    # used for format column type
    # cast_types = {"lcy_current_year": float}
    
    excel_gen.add_dynamic_rows(jsonable_encoder(r_obj), consol_bal_column_mapping, sheet_name="Consolidated Balance")

    # Add totals for columns 2 (Quantity), 3 (Price), and 4 (Total)
    # excel_gen.add_column_totals(columns=[10, 11, 12, 13, 14], data_start_row=3, total_row=len(r_obj) + 3)
    
    list_total = [None]*9 + total
    excel_gen.add_custom_totals(list_total, skip_columns=[9])

    # Or Get Excel file for API response (in-memory)
    excel_file = excel_gen.get_excel_file()

    # Return the Excel file as a streaming response
    return StreamingResponse(
        excel_file,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": "attachment; filename=consolidated_balance.xlsx"}
    )

@app.get("/api/v1/wb/view-gl-balance-by-id", tags=['GL Balance'])
async def view_gl_balance_by_id(
    id: str,
    branches: str = None,
    year: int = None,
    month: int = None,
    page: int = 1,
    size: int = 10,
    lang: str = "",
    rounding: bool = False,
    current_user: User = Depends(get_current_active_user),
):
    lang = lang if lang else current_user.language
    # User permission
    if not core_lib.check_role_permission(current_user.id, 'ConsolidatedBalance', 'VL'):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=core_lib.getLang(
                'permission_denied', lang=current_user.language)
        )
        
    if not branches:
        branches = [current_user.working_branch]
    else:
        branches = branches.split(',')

    Format  = 'FM9,999,999,990.00' if rounding else 'FM9,999,990.000000000'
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
        
    obj     =   db.query(
                    model.id,
                    TBL_CHART_OF_ACCOUNT.account_title,
                    model.currency,
                    model.balance_side,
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
                join(TBL_BRANCH, TBL_BRANCH.id == model.branch_id).\
                join(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id == model.id).\
                order_by(model.branch_id, TBL_CHART_OF_ACCOUNT.id).\
                filter(model.id == id).\
                filter(model.branch_id.in_(accessible_branch))
                
    r_obj   =   db.query(
                    model.id,
                    TBL_CHART_OF_ACCOUNT.account_title,
                    model.currency,
                    model.balance_side,
                    model.branch_id,
                    func.to_char(model.as_of_balance, Format).label('as_of_balance'),
                    func.to_char(model.as_of_prev_month, Format).label('as_of_prev_month'),
                    func.to_char(model.as_of_prev_year, Format).label('as_of_prev_year'),
                    func.to_char(model.current_month, Format).label('current_month'),
                    func.to_char(model.current_year, Format).label('current_year'),
                    func.to_char(model.lcy_as_of_balance, Format).label('lcy_as_of_balance'),
                    func.to_char(model.lcy_as_of_prev_month, Format).label('lcy_as_of_prev_month'),
                    func.to_char(model.lcy_as_of_prev_year, Format).label('lcy_as_of_prev_year'),
                    func.to_char(model.lcy_current_month, Format).label('lcy_current_month'),
                    func.to_char(model.lcy_current_year, Format).label('lcy_current_year'),
                ).\
                join(TBL_BRANCH, TBL_BRANCH.id == model.branch_id).\
                join(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id == model.id).\
                order_by(model.branch_id, TBL_CHART_OF_ACCOUNT.id).\
                filter(model.id == id).\
                filter(model.branch_id.in_(accessible_branch))
                
    if month != system_date.month or year != system_date.year:
        obj   = obj.filter(model.year == year, model.month == month)
        r_obj = db.query(
                    model.id,
                    TBL_CHART_OF_ACCOUNT.account_title,
                    model.currency,
                    model.balance_side,
                    model.branch_id,
                    func.to_char(model.as_of_balance, Format).label('as_of_balance'),
                    func.to_char(model.as_of_prev_month, Format).label('as_of_prev_month'),
                    func.to_char(model.as_of_prev_year, Format).label('as_of_prev_year'),
                    func.to_char(model.current_month, Format).label('current_month'),
                    func.to_char(model.current_year, Format).label('current_year'),
                    func.to_char(model.lcy_as_of_balance, Format).label('lcy_as_of_balance'),
                    func.to_char(model.lcy_as_of_prev_month, Format).label('lcy_as_of_prev_month'),
                    func.to_char(model.lcy_as_of_prev_year, Format).label('lcy_as_of_prev_year'),
                    func.to_char(model.lcy_current_month, Format).label('lcy_current_month'),
                    func.to_char(model.lcy_current_year, Format).label('lcy_current_year'),
                    model.year,
                    model.month
                ).\
                join(TBL_BRANCH, TBL_BRANCH.id == model.branch_id).\
                join(TBL_CHART_OF_ACCOUNT, TBL_CHART_OF_ACCOUNT.id == model.id).\
                order_by(model.branch_id, TBL_CHART_OF_ACCOUNT.id).\
                filter(model.branch_id.in_(accessible_branch)).\
                filter(model.id == id).\
                filter(model.year == year, model.month == month)
                
        
    s_obj = obj.subquery()
    dr_minus_cr = db.query(
        func.to_char(func.sum(case([(s_obj.c.balance_side == 'Dr', s_obj.c.lcy_as_of_balance)], else_=-s_obj.c.lcy_as_of_balance)), Format).label('lcy_as_of_balance'),
        func.to_char(func.sum(case([(s_obj.c.balance_side == 'Dr', s_obj.c.lcy_as_of_prev_month)], else_=-s_obj.c.lcy_as_of_prev_month)), Format).label('lcy_as_of_prev_month'),
        func.to_char(func.sum(case([(s_obj.c.balance_side == 'Dr', s_obj.c.lcy_as_of_prev_year)], else_=-s_obj.c.lcy_as_of_prev_year)), Format).label('lcy_as_of_prev_year'),
        func.to_char(func.sum(case([(s_obj.c.balance_side == 'Dr', s_obj.c.lcy_current_month)], else_=-s_obj.c.lcy_current_month)), Format).label('lcy_current_month'),
        func.to_char(func.sum(case([(s_obj.c.balance_side == 'Dr', s_obj.c.lcy_current_year)], else_=-s_obj.c.lcy_current_year)), Format).label('lcy_current_year'),
    ).\
    first()
    
    total = r_obj.count()
    r_obj = r_obj.offset((page - 1) * size).limit(size)
    total_page = math.ceil(total / size)
    
    return response_msg(
        status = True,
        code   = 200,
        title  = 'GL Balance By ID',
        msg    = 'Data retrieved successful',
        error  = {},
        data   = {
            'consolidated_balance': jsonable_encoder(r_obj.all()),
            'total_lcy_balance'   : jsonable_encoder( dr_minus_cr),
            'total'               : total,
            'total_page'          : total_page,
            'current_page'        : page,
            'size'                : size,
        }
    )

