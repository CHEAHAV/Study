from core.model import *

class EOD_PROGRESS_PARENT():
    id 					= Column(Integer,Sequence('SEQ_EOD_ID', start=1, increment=1), primary_key=True)
    module_name 		= Column(String(30))
    description 		= Column(String(30))
    total_record 		= Column(Integer, default=0)
    completed_record 	= Column(Integer, default=0)
    is_completed 		= Column(Boolean, default=False)
 
 
class TBL_EOD_PROGRESS(EOD_PROGRESS_PARENT, CoreModel):
    pass

class TBL_EOD_PROGRESS_UNAUTH(EOD_PROGRESS_PARENT, CoreModel):
    pass

class TBL_EOD_PROGRESS_HISTORY(EOD_PROGRESS_PARENT, CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)

class TBL_EOD_PROGRESS_DELETED(EOD_PROGRESS_PARENT, CoreModel):
    pass

class TBL_EOD_PROGRESS_REJECTED(EOD_PROGRESS_PARENT, CoreModel):
    re_version = Column(Integer, default='0', primary_key=True)
    re_deleted_at = Column(DateTime, primary_key=True)