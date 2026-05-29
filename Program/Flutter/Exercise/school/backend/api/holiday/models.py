from core.model import *

# Table for holiday and related table
class HOLIDAY_PARENT():
    id          = Column(String(64), primary_key=True)
    month       = Column(Integer, nullable=False)
    year        = Column(Integer, nullable=False)
    description = Column(String(255))

class TBL_HOLIDAY(HOLIDAY_PARENT,CoreModel):
    pass

class TBL_HOLIDAY_UNAUTH(HOLIDAY_PARENT,CoreModel):
    pass

class TBL_HOLIDAY_HISTORY(HOLIDAY_PARENT,CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_HOLIDAY_DELETED(HOLIDAY_PARENT,CoreModel):
    pass

class TBL_HOLIDAY_REJECTED(HOLIDAY_PARENT,CoreModel):
    re_version    = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)

# Table for sub holiday
class SUB_HOLIDAY_PARENT():
    id             = Column(String(64), primary_key=True)
    parent_id      = Column(String(64),primary_key=True, nullable=False)
    description    = Column(String(255), nullable=True)
    description_lc = Column(String(255), nullable=True)
    date_of_holiday= Column(Date)
    
class TBL_HOLIDAY_ITEM(SUB_HOLIDAY_PARENT,CoreModel):
    pass

class TBL_HOLIDAY_ITEM_UNAUTH(SUB_HOLIDAY_PARENT,CoreModel):
    pass

class TBL_HOLIDAY_ITEM_HISTORY(SUB_HOLIDAY_PARENT,CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_HOLIDAY_ITEM_DELETED(SUB_HOLIDAY_PARENT,CoreModel):
    pass

class TBL_HOLIDAY_ITEM_REJECTED(SUB_HOLIDAY_PARENT,CoreModel):
    re_version    = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)