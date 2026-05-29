from main import app
from core.crud_api import *
from .models import *
from .schemas import *
from sqlalchemy.orm import aliased
from api.accounting.gl_line_report.models import TBL_GL_LINE_REPORT

class CUSTOM_CRUDAPI(CRUDAPI):
    INCOME_STATEMENT = aliased(TBL_GL_LINE_REPORT) 
    BALANCE_SHEET = aliased(TBL_GL_LINE_REPORT)
    
    def get_header(self):
        return [
            {"field": "id", "text": "ID"},
            {"field": "income_statement", "text": "Income Statement"},
            {"field": "title", "text": "", "model": self.INCOME_STATEMENT, "label": "income_statement_name"},
            {"field": "balance_sheet", "text": "Balance Sheet"},
            {"field": "title", "text": "", "model": self.BALANCE_SHEET, "label": "balance_sheet_name"}
        ]
        
    def get_list_query(self, model):
        return db.query(model).\
            outerjoin(self.INCOME_STATEMENT, self.INCOME_STATEMENT.id == model.income_statement).\
            outerjoin(self.BALANCE_SHEET, self.BALANCE_SHEET.id == model.balance_sheet)

crud = CUSTOM_CRUDAPI('ReportSetting', 'report-setting', TBL_REPORT_SETTING, {}, schema=ReportSettingSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Report Setting'])


