from typing import Dict
from .models import *
from pydantic import BaseModel, EmailStr, root_validator, validator, Field
from core.db import db


class HolidaySchema(BaseModel):
    id: str | None = None
    month: int
    year: int
    description: str
    
    # @root_validator(pre=True)
    # def inject_user_id(cls, values: Dict):
    #     # Inject user_id into the Pydantic model before validation (modify or set field)
    #     # current_user = values.get("current_user")  # Get injected user context
    #     # if current_user and "user_id" not in values:
    #     #     values["user_id"] = current_user["id"]  # Inject user ID from context
    #     return values
    
    @root_validator(pre=True,allow_reuse=True)
    def validate_valid_value(cls, values:dict):
        lang    = values.get('lang')
        id      = values.get('id')
        year    = values.get('year')
        month = values.get('month')
        is_manual_validation = values.get('is_manual_validation', False)
        error_list = {}
        
        if is_manual_validation:
            if id:
                obj = db.query(TBL_HOLIDAY).\
                    filter(TBL_HOLIDAY.id != id).\
                    filter(TBL_HOLIDAY.year == year).\
                    filter(TBL_HOLIDAY.month == month).\
                    first()
                if obj:
                    error_list.update({"year":'Month and Year is already exist'})
                    
                
            else:
                obj = db.query(TBL_HOLIDAY).\
                    filter(TBL_HOLIDAY.year == year).\
                    filter(TBL_HOLIDAY.month == month).\
                    first()
                if obj:
                    error_list.update({"month":'Month and Year is already exist'})
                
                
            if error_list:

                # raise NameError(error_list)
                raise ValueError(error_list)
              
        return values

class SubHolidaySchema(BaseModel):
    id: str | None = None
    description: str | None = None
    description_lc: str | None = None
    date_of_holiday: str | None = None
    
class SubHolidayListSchema(BaseModel):
    sub_item: list[SubHolidaySchema] | None = None  