import inspect
import re
import time
from datetime import datetime, date, timedelta
from api.system_date.models import TBL_SYSTEM_DATE
from api.accounting.account.models import TBL_ACCOUNT
from api.accounting.consolidated_balance.models import *
from api.accounting.chart_of_account.models 	import *
from core.logger import eodLogger
import lib.helper as helper
from core.redis import redis_client
import json
from core.eod_db import SessionLocal

def copyData(Source,Destination, ExtraField = {}, ID = [], SourceIsDataObj = False, db = None):
    try:
        Sources = Source
        if not SourceIsDataObj:
            if ID:
                Sources = Source.query.filter(Source.id.in_(ID))
                Keys 	= Destination.__table__.columns
            else:
                Sources = Source.query
            
        Keys	= Destination.__table__.columns

        for rec in Sources:
            Data = {}
            for col in Keys:
                if hasattr(rec,col.name):
                    Data.update({col.name:getattr(rec,col.name)})

            Data.update(ExtraField)
            db.add(Destination(**Data))

        return True, 'Copying data is successfuly'

    except Exception as e:
        db.rollback()
        raise

def updateDailyCOABalance():
    db = SessionLocal()
    try:
        CCOAObj			= db.query(TBL_CONSOLIDATED_BALANCE).all()
        SystemDate		= db.query(TBL_SYSTEM_DATE).first().current_system_date
        TotalRecord 	= len(CCOAObj)
        CompletedRecord	= 1
        eodLogger.debug('Backup Daily COA Balance')
        
        for c in CCOAObj:
            DCOABObj = db.query(TBL_DAILY_COA_BALANCE).\
                    filter(TBL_DAILY_COA_BALANCE.chart_of_account == c.id).\
                    filter(TBL_DAILY_COA_BALANCE.system_date == SystemDate).\
                    filter(TBL_DAILY_COA_BALANCE.branch_id == c.branch_id).first()

            if DCOABObj:
                DCOABObj.Amount = c.as_of_balance

            else:
                DCOABObj = db.query(TBL_DAILY_COA_BALANCE).\
                        filter(TBL_DAILY_COA_BALANCE.chart_of_account == c.id).\
                        filter(TBL_DAILY_COA_BALANCE.system_date < SystemDate).\
                        filter(TBL_DAILY_COA_BALANCE.branch_id == c.branch_id).\
                        order_by(TBL_DAILY_COA_BALANCE.system_date.desc()).\
                        first()

                if (DCOABObj and DCOABObj.amount != c.as_of_balance) or not DCOABObj:
                    DCOABObj = TBL_DAILY_COA_BALANCE(
                                    branch_id        = c.branch_id,
                                    system_date      = SystemDate,
                                    chart_of_account = c.id,
                                    balance_side     = c.balance_side,
                                    amount           = c.as_of_balance
                                )
            db.add(DCOABObj)
            helper.updateEODProgressing('BackupCOABalance','Backup COA Balance',TotalRecord, CompletedRecord, db)
            CompletedRecord += 1
            db.commit()

    except Exception as e:
        redis_client.set('eod_running', json.dumps({
            'status'  : 'error',
            'error'   : str(e),
            'datetime': None
        }))
        eodLogger.error(f"Error backup COA balance {str(e)}")
        db.rollback()
        raise
    finally:
        db.close()

def updateDailyAccountBalance():
    db = SessionLocal()
    try:
        AObj			= db.query(TBL_ACCOUNT)
        SystemDate		= db.query(TBL_SYSTEM_DATE).first().current_system_date
        TotalRecord 	= AObj.count()
        CompletedRecord	= 1
        eodLogger.debug('Backup Daily Account Balance')
        for c in AObj:
            DABObj	= db.query(TBL_DAILY_ACCOUNT_BALANCE).\
                    filter(TBL_DAILY_ACCOUNT_BALANCE.account_id == c.id).\
                    filter(TBL_DAILY_ACCOUNT_BALANCE.system_date == SystemDate).\
                    filter(TBL_DAILY_ACCOUNT_BALANCE.branch_id == c.branch_id).first()

            if DABObj:
                DABObj.amount = c.balance

            else:
                DABObj = db.query(TBL_DAILY_ACCOUNT_BALANCE).\
                    filter(TBL_DAILY_ACCOUNT_BALANCE.account_id == c.id).\
                    filter(TBL_DAILY_ACCOUNT_BALANCE.system_date < SystemDate).\
                    filter(TBL_DAILY_ACCOUNT_BALANCE.branch_id == c.branch_id).\
                    order_by(TBL_DAILY_ACCOUNT_BALANCE.system_date.desc()).\
                    first()

                if (DABObj and DABObj.amount != c.balance) or not DABObj:
                    DABObj = TBL_DAILY_ACCOUNT_BALANCE(
                                branch_id    = c.branch_id,
                                system_date  = SystemDate,
                                account_id   = c.id,
                                balance_side = c.balance_side,
                                amount       = c.balance
                            )
            
            db.add(DABObj)

            helper.updateEODProgressing('BackupAccountBalance','Backup Account Balance',TotalRecord, CompletedRecord, db)
            CompletedRecord += 1
            db.commit()

    except Exception as e:
        redis_client.set('eod_running', json.dumps({
            'status'  : 'error',
            'error'   : str(e),
            'datetime': None
        }))
        eodLogger.error(f"Error backup account balance {str(e)}")
        db.rollback()
        raise
    finally:
        db.close()

def convertObjToDict(Obj):
    try:
        return {c.key: getattr(Obj, c.key) for c in inspect(Obj).mapper.column_attrs}
    except Exception as e:
        raise e

def convertObjToDictJson(Obj):
    try:
        return {c.key: str(getattr(Obj, c.key)) for c in inspect(Obj).mapper.column_attrs}
    except Exception as e:
        raise e

def movingData(Source, Destination, ID='', ExtraField = {}, Condition = [], db = None):
    try:
        if Condition:
            Sources = Source.query.filter(**Condition)
        else:
            Sources = Source.query.filter(Source.id == ID)

        Keys 	= db.inspect(Destination).columns.keys()
            
        for rec in Sources:
            Data = {}
            for col in Keys:
                if hasattr(rec,col):
                    Data.update({col:getattr(rec,col)})

            Data.update(ExtraField)
            db.add(Destination(**Data))
        Sources.delete()

    except Exception as e:
        raise 

def copyDataWithFilter(Source, Destination, ID='', ExtraField = {}, Condition = [], db = None):
    try:
        if Condition:
            Sources = Source.query.filter(*Condition)
        else:
            Sources = Source.query.filter(Source.id == ID)

        Keys 	= db.inspect(Destination).columns.keys()
            
        for rec in Sources:
            Data = {}
            for col in Keys:
                if hasattr(rec,col):
                    Data.update({col:getattr(rec,col)})

            Data.update(ExtraField)
            db.add(Destination(**Data))

    except Exception as e:
        db.rollback()
        raise
  
def check_phone_number(PhoneNumber):
    Pattern    = re.compile("^([0-9]+)+$")
    IsNumber   = bool(Pattern.match(PhoneNumber))
    Code       = PhoneNumber[:3]
    Length     = len(PhoneNumber[5:])
    Prefix     = "0"+PhoneNumber[3:5]
    PrefixDict = {
        "6":['010', '011', '012', '013', '014', '015', '016', '017', '060', '061', '066', '067', '068', '069', '070', '077', '078', '079', '080', '081', '083', '085', '084', '086', '087', '089', '090', '092', '093', '095', '098', '099'], 		
        "7":['012', '023', '018', '031', '038', '039', '071', '076', '088', '096', '097'] 	
    }

    if not IsNumber:
        return False

    if PhoneNumber[0] == '0':
        if Code not in PrefixDict.get(str(len(PhoneNumber[3:])), []):
            return False

    elif Code != '855' or Length not in [6,7] or Prefix not in PrefixDict.get(str(Length), []):
        return False

    return True 

def get_auditrial():
    return_data = dict(
        re_version    = 0,
        authorization = [],
        re_status     = 'AUTH',
        re_created_by = 'SYSTEM',
        re_created_at = datetime.now(),
        system_date    = time.strftime('%Y-%m-%d %H:%M:%S'),
        branch_id     = 'HO'
    )
    return return_data