from .models import *
from pydantic import BaseModel

class ReportSettingSchema(BaseModel):
    id              : str
    income_statement: str = None
    balance_sheet   : str = None