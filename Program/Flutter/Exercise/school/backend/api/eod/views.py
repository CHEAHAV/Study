# from api.eod.invoice_collection import InvoiceCollection
from api.eod.models import TBL_EOD_PROGRESS
from api.system_date.models import TBL_SYSTEM_DATE
from core.db_session import get_db
from sqlalchemy.orm import Session
from core.eod_db import SessionLocal
from main import app
from core.security import *
import lib.datalib as data_lib
from datetime import datetime as dt
import json
import lib.helper as helper
from api.batch_job.models import TBL_BATCH_JOB
import lib.date_tool as datetool
from core.redis import redis_client
from api.branch.models import TBL_BRANCH
from api.accounting.consolidated_balance.models import TBL_CONSOLIDATED_BALANCE
from api.accounting.account.models import TBL_ACCOUNT
from api.system_setting.models import TBL_SYSTEM_SETTING
from api.backup_restore.views import backup_db
from core.logger import eodLogger
import threading
import core.lib as core_lib
from lib.firebase import FirebaseNotification

@app.get("/api/v1/wb/eod-info", tags=['End of Day'])
async def end_of_day_info(
    current_user: User    = Depends(get_current_active_user),
    lang        : str     = '',
    db          : Session = Depends(get_db)
):
    # db = SessionLocal()
    try:
        data = []
        total_record = 0
        total_completed_record = 0
        lang   = lang or current_user.language
        sd_obj = db.query(TBL_SYSTEM_DATE).first()
        obj    = db.query(TBL_EOD_PROGRESS) \
                .join(TBL_BATCH_JOB, TBL_EOD_PROGRESS.module_name == TBL_BATCH_JOB.tool_name) \
                .order_by(TBL_BATCH_JOB.order.asc()) \
                .all()
        
        for i in obj:
            data.append({
                'id'              : i.id,
                'module_name'     : i.module_name,
                'description'     : i.description,
                'total_record'    : i.total_record,
                'completed_record': i.completed_record,
                'is_completed'    : i.is_completed
            })
            total_record += i.total_record
            total_completed_record += i.completed_record
        
        eod_running = json.loads(redis_client.get('eod_running'))  
        eod_status = eod_running.get('status')
        eod_error = True if eod_status == 'error' else False
        return response_msg('End Of Day','', 200, True, data={
            'main': {
                'total_record'          : total_record,
                'total_completed_record': total_completed_record,
                'is_completed'          : True if total_record == total_completed_record and (total_record + total_completed_record) > 0 else False,
                'eod_error'             : eod_error
            },
            'list': data, 
            'system_date': sd_obj.current_system_date.strftime('%Y-%m-%d')
        })
    except Exception as e:
        raise e
    
    finally:
        db.close()
   
@app.post("/api/v1/wb/eod", tags=['End of Day']) 
def end_of_day(
    current_user: User = Depends(get_current_active_user), 
    db: Session = Depends(get_db),
    lang        : str = 'en',
):
    try:
        # Check user permission
        if not core_lib.check_role_permission(current_user.id, 'EOD', 'EP'):
            return response_msg('End of Day', core_lib.getLang('permission_denied', lang=lang), 403, False)
        
        # Check if the EOD option is set to manual
        setting_obj = db.query(TBL_SYSTEM_SETTING).first()
        if setting_obj and setting_obj.eod_option == 'auto':
            return response_msg(
                'End of Day', 
                'The End of Day process is currently set to automatic. Please update the system settings to initiate the process manually.', 
                403,
                False
            )
        print('==== EOD is Starting ====')                     
        # Check if the EOD process is already running
        eod_running = redis_client.get('eod_running')
        
        if eod_running:
            eod_progress = db.query(TBL_EOD_PROGRESS).all()

            eod_status = json.loads(eod_running).get('status')
            if eod_status == 'progress' and all(record.total_record != 0 for record in eod_progress):
                return response_msg('End of Day', 'End of Day process is already running', 403, False)
            elif eod_status == 'error':
                return response_msg('End of Day', 'End of Day process is failed', 503, False)
                
        # EOD not yet running then set a key in Redis to indicate that the EOD process is running
        redis_client.set('eod_running', json.dumps({
            'status'  : 'progress',
            'datetime': dt.now().strftime('%Y-%m-%d %H:%M:%S') 
        }))
        
        # Create EOD progress
        create_eod_progress(db)
        
        # Tasks Scheduler
        threading.Thread(target=run_eod).start()
        
        return response_msg('End of Day', 'End of Day process has been started successfully', 201, True)
        
    except Exception as e:
        db.rollback()
        raise e
    
    # finally:
    #     db.close()

def run_eod():
    print('==== EOD is Running ====')
    with SessionLocal() as db:
        try:
            # Get system date
            sd_obj = db.query(TBL_SYSTEM_DATE).first()
            batch_jobs = db.query(TBL_BATCH_JOB). \
                    filter(TBL_BATCH_JOB.enable == True). \
                    order_by(TBL_BATCH_JOB.order.asc()). \
                    all()

            po_invoice = InvoiceCollection('po')
            so_invoice = InvoiceCollection('so')
                
            eodLogger.debug("Starting End of Day process")
            if sd_obj:
                eodLogger.debug(f"Current system date: {sd_obj.current_system_date}")
                # Define a mapping of tool names to functions
                tool_functions = {
                    'CloseMonth'               : me.closeMonth, #done
                    'Revaluation'              : doRevaluation,
                    'BackupCOABalance'         : data_lib.updateDailyCOABalance, #done
                    'BackupAccountBalance'     : data_lib.updateDailyAccountBalance, #done
                    'UpdateSystemDate'         : update_system_date, #done
                    'BackupEODData'            : backup_eod_data, #done
                    'BackupSODData'            : backup_sod_data, #done
                    'PostAllSalePayment'       : post_all_sale_payment,
                    'SettingSaleDiscountStatus': helper.setting_sale_discount_status, #done
                    'UpdatePOInvoiceStatusDueToday'    : po_invoice.update_status_due_today,
                    'UpdateSOInvoiceStatusDueToday'    : so_invoice.update_status_due_today,
                    'UpdatePOInvoiceStatusPastDue'     : po_invoice.update_status_due_past,
                    'UpdateSOInvoiceStatusPastDue'     : so_invoice.update_status_due_past,
                }
                
                # Execute the corresponding function for each enabled batch job
                log_data = []
                for job in batch_jobs:
                    eodLogger.debug(f"Starting job: {job.tool_name}")
                    if job.tool_name in tool_functions:
                        eodLogger.debug(f"Starting job: {job.tool_name} at {dt.now()}")
                        print(f" ===== Starting job: {job.tool_name} at {dt.now()} =====")
                        tool_functions[job.tool_name]()
                    
                        # Update EOD process is failed
                        eod_progress = db.query(TBL_EOD_PROGRESS).filter(
                            TBL_EOD_PROGRESS.module_name == job.tool_name
                        ).first()
                        
                        log_data.append({
                            'module_name'     : job.tool_name,
                            'description'     : job.description,
                            'total_record'    : eod_progress.total_record,
                            'completed_record': eod_progress.completed_record,
                            'is_completed'    : eod_progress.completed_record == eod_progress.total_record,
                            'datetime'        : eod_progress.re_updated_at.strftime('%Y-%m-%d %H:%M:%S') if eod_progress.re_updated_at else None
                        })
                        eodLogger.debug(f"Completed job: {job.tool_name} at {dt.now()}")
                        
                # Check all is_completed in log_data equal to True
                is_completed = all(record['is_completed'] for record in log_data)
                if is_completed:
                    # db.commit()
                    # time.sleep(5)
                    redis_client.set('eod_running', json.dumps({
                        'status'  : 'completed',
                        'datetime': dt.now().strftime('%Y-%m-%d %H:%M:%S')
                    }))
                    eodLogger.debug(f"End of Day process has been completed successfully")
                    # Push notification
                    helper.push_eod_notification(log_data, 'End of Day process has been completed successfully')
                    
                else:
                    redis_client.set('eod_running', json.dumps({
                        'status'  : 'error',
                        'error'   : 'EOD run failed',
                        'datetime': dt.now().strftime('%Y-%m-%d %H:%M:%S')
                    }))
                    eodLogger.error(f"End of Day process has been failed")
                    # Push notification
                    helper.push_eod_notification(log_data, 'End of Day process has been failed')
                
            else:
                update_system_date()
                eodLogger.debug(f"Update System Date has been completed successfully")
                
            # db.commit()
                        
        except Exception as e:
            # Push notification
            eodLogger.error(f"End of Day process has been failed: {e}")
            helper.push_eod_notification(e, 'End of Day process has been failed', True)
            db.rollback()
            raise e
        
        # finally:
        #     db.close()
        
def update_system_date():
    db = SessionLocal()
    try:
        sd_obj = db.query(TBL_SYSTEM_DATE).first()
        if sd_obj:
            sd_obj.current_system_date += timedelta(days=1)
        else:
            sd_obj = TBL_SYSTEM_DATE(
                id=1,
                current_system_date=dt.now().date(),
                re_created_at=dt.now().date()
            )
            
        helper.updateEODProgressing('UpdateSystemDate','Update System Date',1, 1, db)
        db.add(sd_obj)
        db.commit()

    except Exception as e:
        db.rollback()
        raise e
    
    finally:
        db.close()    
    
def backup_eod_data():
    db = SessionLocal()
    try:
        backup_db('eod', 'en', 'System Backup EOD data')
        helper.updateEODProgressing('BackupEODData','Backup EOD Data',1, 1, db)
        db.commit()
    except Exception as e:
        db.rollback()
        raise e
    
    finally:
        db.close()  
    
def backup_sod_data():
    db = SessionLocal()
    try:
        backup_db('sod', 'en', 'System Backup SOD data')
        helper.updateEODProgressing('BackupSODData','Backup SOD Data',1, 1, db)
        db.commit()
    except Exception as e:
        db.rollback()
        raise e
    
    finally:
        db.close()  

def initialTotalRecordForEODRunning(module, db=None):
    total_record = 0
    po_invoice = InvoiceCollection('po')
    so_invoice = InvoiceCollection('so')
    
    if module == 'CloseMonth':
        date_tool    = datetool.DATE_TOOL(db)
        month_end    = date_tool.isMonthEnd()
        year_end     = date_tool.isYearEnd()
        total_record = 1
        
        if month_end or year_end:
            branch_obj   = db.query(TBL_BRANCH).all()
            total_record = len(branch_obj)
        
    elif module == 'Revaluation':
        branch_obj   = db.query(TBL_BRANCH).all()
        total_record = len(branch_obj)
    elif module == 'BackupCOABalance':
        ccoa_obj     = db.query(TBL_CONSOLIDATED_BALANCE).all()
        total_record = len(ccoa_obj)
    elif module == 'BackupAccountBalance':
        account_obj  = db.query(TBL_ACCOUNT).all()
        total_record = len(account_obj)
    elif module == 'UpdateSystemDate':
        total_record = 1
    elif module == 'BackupEODData':
        total_record = 1
    elif module == 'BackupSODData':
        total_record = 1
    elif module == 'SettingSaleDiscountStatus':
        total_record = 1
    elif module == 'PostAllSalePayment':
        total_record = 1
    elif module == 'UpdatePOInvoiceStatusDueToday':
        total_record = po_invoice.query_status_due_today(db).count() or 1
    elif module == 'UpdateSOInvoiceStatusDueToday':
        total_record = so_invoice.query_status_due_today(db).count() or 1
    elif module == 'UpdatePOInvoiceStatusPastDue':
        total_record = po_invoice.query_status_past_due(db).count() or 1
    elif module == 'UpdateSOInvoiceStatusPastDue':
        total_record = so_invoice.query_status_past_due(db).count() or 1
        
    return total_record

@app.get("/api/v1/wb/eod-health-check", tags=['End of Day'])
async def eod_health_check(
    db: Session = Depends(get_db)
):
    try:
        batch_jobs = db.query(TBL_BATCH_JOB). \
            filter(TBL_BATCH_JOB.enable == True,). \
            order_by(TBL_BATCH_JOB.order.asc()). \
            all()
            
        total_record = 0
        for job in batch_jobs:
            total_record += initialTotalRecordForEODRunning(job.tool_name, db)
            
        eod_progress = db.query(TBL_EOD_PROGRESS).all()

        if eod_progress:
            last_updated = eod_progress[-1].re_updated_at
            if all(record.is_completed for record in eod_progress):
                if last_updated and (dt.now() - last_updated).total_seconds() > 6 or not last_updated:
                    redis_client.set('eod_running', json.dumps({
                        'status'      : 'idle',
                        'datetime'    : None,
                        'total_record': total_record
                    }))
                    eodLogger.error(f"====== EOD process is idle ==== case is completed")
        else:
            redis_client.set('eod_running', json.dumps({
                'status'      : 'idle',
                'datetime'    : None,
                'total_record': total_record
            }))

        eod_running = redis_client.get('eod_running')
        if isinstance(eod_running, bytes):
            eod_running = eod_running.decode('utf-8')
        
        eod_running = json.loads(eod_running)

        if "total_record" not in eod_running:
            eod_running["total_record"] = total_record
        
        return eod_running if eod_running else {'status': 'idle', 'datetime': None, 'total_record': total_record}
    except Exception as e:
        raise e
    
    finally:
        db.close()
    
def create_eod_progress(db=None):
    batch_jobs = db.query(TBL_BATCH_JOB). \
        filter(TBL_BATCH_JOB.enable == True,). \
        order_by(TBL_BATCH_JOB.order.asc()). \
        all()
    
    # Truncate existing EOD progress
    db.query(TBL_EOD_PROGRESS).delete()
        
    for job in batch_jobs:
        total_record = initialTotalRecordForEODRunning(job.tool_name, db)
        helper.updateEODProgressing(job.tool_name, job.description, total_record, 0, db)
    db.commit()
    return True, ''

# Reset EOD progress
@app.get("/api/v1/wb/reset-eod-progress", tags=['End of Day'])
async def reset_eod_progress(
    current_user: User = Depends(get_current_active_user), 
    db: Session = Depends(get_db)
):
    redis_client.set('eod_running', json.dumps({
        'status'  : 'idle',
        'datetime': None
    }))
    
    db.query(TBL_EOD_PROGRESS).delete()
    db.commit()
    
    return response_msg('End of Day', 'EOD progress has been reset', 200, True)