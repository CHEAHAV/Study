from api.accounting.consolidated_balance.models import TBL_CONSOLIDATED_BALANCE, TBL_CONSOLIDATED_BALANCE_BACKUP
from api.currency.models import TBL_CURRENCY
from main import app, Body
from core.crud_api import *
from .models import *
from .schemas import *


class COA_CRUD_API(CRUDAPI):
    query_fields = ["id","account_title"]

    def get_header(self):
        return [
            {"field": "id", "text": "ID"},
            {"field": "account_title", "text": "Account Title"},
            {"field": "account_type", "text": "Account Type"},
            {"field": "account_classification", "text": "Account Classification"},
            {"field": "main_account", "text": "Main Account"},
            {"field": "currency", "text": "Currency ID"},
            {"field": "description", "model": TBL_CURRENCY, "label":"currency_name", "text": "Currency Name"},
            {"field": "posting_side", "text": "Posting Side"},
            {"field": "balance_side", "text": "Balance Side"},
            {"field": "allow_negative_balance", "text": "Allow Negative Balance"},
            {"field": "allow_posting", "text": "Allow Posting"},
            {"field": "allow_direct_posting", "text": "Allow Direct Posting"},
            {"field": "active", "text": "Active"},
            {"field": "description", "text": "Description"},
        ]
    
    def get_list_query(self, model):
        return db.query(model).outerjoin(TBL_CURRENCY, TBL_CURRENCY.id==model.currency)
    
    def before_update(self):
        if not self.get_num_of_auth():
            obj = db.query(TBL_CHART_OF_ACCOUNT).filter(TBL_CHART_OF_ACCOUNT.id == self.id).first()
            if obj.balance_side != self.item['balance_side']:
                self.update_consolidated_balance(self.item)
                    
        return True, None
    
    def before_approve(self):
        un_auth_obj = db.query(TBL_CHART_OF_ACCOUNT_UNAUTH).filter(TBL_CHART_OF_ACCOUNT_UNAUTH.id == self.id).first()
        auth_obj = db.query(TBL_CHART_OF_ACCOUNT).filter(TBL_CHART_OF_ACCOUNT.id == self.id).first()
        if un_auth_obj.balance_side != auth_obj.balance_side:
            coa_dict = jsonable_encoder(un_auth_obj)
            self.update_consolidated_balance(coa_dict)
                
        return True, None

    def update_consolidated_balance(self, coa_dict):
        obj = db.query(TBL_CONSOLIDATED_BALANCE).filter(TBL_CONSOLIDATED_BALANCE.id == self.id).first()
        if obj and obj.balance_side == coa_dict['balance_side']:
            return
        
        c_obj = db.query(TBL_CONSOLIDATED_BALANCE).filter(TBL_CONSOLIDATED_BALANCE.id == self.id).all()
        cb_obj = db.query(TBL_CONSOLIDATED_BALANCE_BACKUP).filter(TBL_CONSOLIDATED_BALANCE_BACKUP.id == self.id).all()
        for c in c_obj:
            c.balance_side         = coa_dict['balance_side']
            c.as_of_balance        = -c.as_of_balance
            c.current_month        = -c.current_month
            c.current_year         = -c.current_year
            c.as_of_prev_month     = -c.as_of_prev_month
            c.as_of_prev_year      = -c.as_of_prev_year
            c.lcy_as_of_balance    = -c.lcy_as_of_balance
            c.lcy_current_month    = -c.lcy_current_month
            c.lcy_current_year     = -c.lcy_current_year
            c.lcy_as_of_prev_month = -c.lcy_as_of_prev_month
            c.lcy_as_of_prev_year  = -c.lcy_as_of_prev_year
            db.add(c)
            
        for cb in cb_obj:
            cb.balance_side         = coa_dict['balance_side']
            cb.as_of_balance        = -cb.as_of_balance
            cb.current_month        = -cb.current_month
            cb.current_year         = -cb.current_year
            cb.as_of_prev_month     = -cb.as_of_prev_month
            cb.as_of_prev_year      = -cb.as_of_prev_year
            cb.lcy_as_of_balance    = -cb.lcy_as_of_balance
            cb.lcy_current_month    = -cb.lcy_current_month
            cb.lcy_current_year     = -cb.lcy_current_year
            cb.lcy_as_of_prev_month = -cb.lcy_as_of_prev_month
            cb.lcy_as_of_prev_year  = -cb.lcy_as_of_prev_year
            db.add(cb)

crud = COA_CRUD_API('ChartOfAccount','chart-of-account', TBL_CHART_OF_ACCOUNT,{},schema=ChartOfAccountSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['ChartOfAccount'])
