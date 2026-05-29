from main import app
from core.crud_api import *
from .models import *
from .schemas import *
from api.system_date.models import * 
from api.currency.models import *

class CUSTOM_CRUDAPI(CRUDAPI):
    query_fields = ['description']
    def get_header(self):
        return [
            {"field": "id", "text": "ID"},
            {"field": "description", "text": "Description"},
            {"field": "buy_rate", "text": "Buy Rate"},
            {"field": "sell_rate", "text": "Sell Rate"},
            {"field": "mid_rate", "text": "Mid Rate"},
            {"field": "reporting_rate", "text": "Reporting Rate"},
            {"field": "gdt_rate", "text": "GDT Rate"},
            {"field": "minimum_unit", "text": "Minimum Unit"},
            {"field": "decimal_place", "text": "Decimal Place"},
            {"field": "currency_sign", "text": "Currency Sign"},
            {"field": "revaluation_rate", "text": "Revaluation Rate"},
            {"field": "other_rate", "text": "Other Rate"},
            {"field": "system_date", "text": "System Date"},
        ]
        
    def after_update(self):
        if not self.get_num_of_auth():
            system_date = db.query(TBL_SYSTEM_DATE).first()
            currency = db.query(TBL_CURRENCY).filter(TBL_CURRENCY.id==self.id).first()
            if currency and system_date.current_system_date:
                currency.system_date = system_date.current_system_date
                db.add(currency)
                db.commit()
        
        return True, ''

    def after_approve(self):
        system_date = db.query(TBL_SYSTEM_DATE).first()
        currency = db.query(TBL_CURRENCY).filter(TBL_CURRENCY.id==self.id).first()
        if currency and system_date.current_system_date:
            currency.system_date = system_date.current_system_date
            db.add(currency)
            db.commit()
            
        return True, ''


crud = CUSTOM_CRUDAPI('Currency', 'currencies', TBL_CURRENCY, {}, schema=CountrySchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Currency'])