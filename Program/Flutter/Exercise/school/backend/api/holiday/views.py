from main import app
from core.crud_api import *
from .models import *
from .schemas import *

class CUSTOM_CRUDAPI(CRUDAPI):
    query_fields = ['description']
    

    def get_header(self):
        return [
                {"field": "id", "text": "ID"},
                {"field": "month", "text": "Month"},
                {"field": "year", "text": "year"},
                {"field": "description", "text": "Description"},
            ]
    
    def get_sub_header(self):
        return {
            "sub_item":[
                            {"field": "id", "text": "ID"},
                            {"field": "date_of_holiday", "text": "Date of Holiday"},
                            {"field": "description", "text": "Description"},
                            {"field": "description_lc", "text": "Description (LC)"},
                        ]
        }
        
    def before_save(self):
        errors = {}
        count = 0

        year = self.item.get('year')
        month = self.item.get('month')
        doh  = []
        for v in self.sub_item['sub_item']:
            s_d = v['date_of_holiday'].split('-')
            if int(s_d[0]) != year or int(s_d[1]) != month:
                errors.update({"%s"%(count): { 'date_of_holiday' : 'Date of holiday must be in the same year and month'}})
                

            obj = db.query(TBL_HOLIDAY_ITEM).filter(TBL_HOLIDAY_ITEM.date_of_holiday == v['date_of_holiday']).first()
            if obj:
                errors.update({"%s"%(count): { 'date_of_holiday' : 'Date of holiday is already exist'}})
            
            count += 1
            
            if v['date_of_holiday'] in doh:
                errors.update({"%s"%(count): { 'date_of_holiday' : 'Date of holiday cannot duplicate'}})
            
            doh.append(v['date_of_holiday'])
            
        if errors:

            raise ValueError({"sub_item":errors})
        
        return True,''
    
    def before_update(self):
        errors = {}
        count = 0

        year = self.item.get('year')
        month = self.item.get('month')
        doh  = []
        
        for v in self.sub_item['sub_item']:
            s_d = v['date_of_holiday'].split('-')
            if int(s_d[0]) != year or int(s_d[1]) != month:
                errors.update({"%s"%(count): { 'date_of_holiday' : 'Date of holiday must be in the same year and month'}})
                
            if v['id']:
                obj = db.query(TBL_HOLIDAY_ITEM).\
                    filter(TBL_HOLIDAY_ITEM.id != v['id']).\
                    filter(TBL_HOLIDAY_ITEM.date_of_holiday == v['date_of_holiday']).\
                    first()
                if obj:
                    errors.update({"%s"%(count): { 'date_of_holiday' : 'Date of holiday is already exist'}})
                
            else:
                obj = db.query(TBL_HOLIDAY_ITEM).filter(TBL_HOLIDAY_ITEM.date_of_holiday == v['date_of_holiday']).first()
                if obj:
                    errors.update({"%s"%(count): { 'date_of_holiday' : 'Date of holiday is already exist'}})
            
            if v['date_of_holiday'] in doh:
                errors.update({"%s"%(count): { 'date_of_holiday' : 'Date of holiday cannot duplicate'}})
            
            doh.append(v['date_of_holiday'])
            count += 1
            
        if errors:

            raise ValueError({"sub_item":errors})
        
        return True,''

crud = CUSTOM_CRUDAPI('Holiday', 'holiday', TBL_HOLIDAY, {'sub_item': TBL_HOLIDAY_ITEM}, schema=HolidaySchema, sub_schema=SubHolidayListSchema)
crud.init_route()
app.include_router(crud.router, prefix="/api/v1", tags=['Holiday'])