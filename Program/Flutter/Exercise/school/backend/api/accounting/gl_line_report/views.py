from decimal import Decimal
from api.accounting.account_product.models import TBL_ACCOUNT_PRODUCT
from api.accounting.chart_of_account.models import TBL_CHART_OF_ACCOUNT
from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *
from api.accounting.acc_setting.models import TBL_ACC_SETTING
import lib.accounting_tool as at
from lib.helper import getRevaluationRate
import lib.datalib as dl
import lib.acc_validation as av

class GL_REPORT_MAPPING_CRUD_API(CRUDAPI):
  query_fields = ['title']
  
  def get_header(self):
    return [
        {"field": "id", "text": "ID"},
        {"field": "title"},
        {"field": "title_lc"},
        {"field": "balance_period"}
    ]
    
  def get_header_sub(self):
    return {
        'line_report_detail': [
            {"field": "line_number", "text": "Line Number"},
            {"field": "description", "text": "Description"},
            {"field": "tab_indent", "text": "Tab Indent"},
            {"field": "style", "text": "Style"},
            {"field": "color", "text": "Color"},
            {"field": "line_type", "text": "Line Type"},
            {"field": "list_coa", "text": "List COA"}
        ]
    }
  

crud = GL_REPORT_MAPPING_CRUD_API(
  'GLLineReport','gl-line-report', TBL_GL_LINE_REPORT,
  {'line_report_detail': TBL_GL_LINE_REPORT_DETAIL},
  schema=GLLineReportSchema, sub_schema=GLLineReportListSchema
)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['GL Line Report'])
