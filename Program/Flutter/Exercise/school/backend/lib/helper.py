from api.accounting.accounting_period.models import TBL_ACCOUNTING_PERIOD
from api.accounting.transaction.models import TBL_TRANSACTION
from api.accounting.account.models import TBL_ACCOUNT
from api.accounting.chart_of_account.models import TBL_CHART_OF_ACCOUNT
from api.accounting.fund_transfer.models import TBL_FUND_TRANSFER
from api.accounting.consolidated_balance.models import TBL_CONSOLIDATED_BALANCE
from api.accounting.acc_setting.models import TBL_ACC_SETTING, TBL_ACC_SETTING_DETAIL
from api.currency.models import TBL_CURRENCY, TBL_CURRENCY_HISTORY

from api.system_date.models import TBL_SYSTEM_DATE
from api.eod.models import TBL_EOD_PROGRESS
from api.system_setting.models import TBL_SYSTEM_SETTING

# from core.db import db
from core.eod_db import SessionLocal
from core.logger import eodLogger
from sqlalchemy import func
from datetime import datetime
import requests
import os
import math



def loadCurrency(db=None):
    try:
        return db.query(TBL_CURRENCY).all()

    except Exception as e:
        raise

def loadAccSettingObj(db=None):
    try:
        return db.query(TBL_ACC_SETTING).first()

    except Exception as e:
        raise

def loadSystemSettingDetailObj(currency='', db=None):
    try:
        return db.query(TBL_ACC_SETTING_DETAIL).\
                    filter(TBL_ACC_SETTING_DETAIL.currency_id == currency).\
                    first()

    except Exception as e:
        raise

def loadPositionCOA(currency='', db=None):
    try:
        return db.query(TBL_ACC_SETTING_DETAIL).\
                filter(TBL_ACC_SETTING_DETAIL.currency_id == currency).\
                first().position_coa

    except Exception as e:
        raise

def loadSystemDate(db=None):
    SystemDateObj = db.query(TBL_SYSTEM_DATE).first()

    if SystemDateObj:
        return SystemDateObj.current_system_date

    return ''

def getRevaluationRate(Currency, TransactionDate='', db=None):
    try:
        SystemDate  	=	str(loadSystemDate(db))
        TransactionDate =	str(TransactionDate)
        if TransactionDate == '':
            TransactionDate	=	SystemDate

        if str(SystemDate) <= TransactionDate:
            ExchangRate	=	db.query(TBL_CURRENCY).get(Currency).revaluation_rate

        else:
            ExchangRateObj	=	db.query(TBL_CURRENCY_HISTORY).\
                                filter(TBL_CURRENCY_HISTORY.system_date <= TransactionDate).\
                                filter(TBL_CURRENCY_HISTORY.id == Currency).\
                                order_by(
                                    TBL_CURRENCY_HISTORY.system_date.desc(),
                                    TBL_CURRENCY_HISTORY.re_version.desc()
                                ).first()

            if ExchangRateObj:
                ExchangRate =	ExchangRateObj.revaluation_rate

            else:
                ExchangRateObj	=	db.query(TBL_CURRENCY_HISTORY).\
                                    filter(TBL_CURRENCY_HISTORY.system_date > TransactionDate).\
                                    filter(TBL_CURRENCY_HISTORY.id == Currency).\
                                    order_by(TBL_CURRENCY_HISTORY.system_date.asc()).first()
                if ExchangRateObj:

                    ExchangRateObj	=	db.query(TBL_CURRENCY_HISTORY).\
                                        filter(TBL_CURRENCY_HISTORY.system_date == ExchangRateObj.system_date).\
                                        filter(TBL_CURRENCY_HISTORY.id == Currency).\
                                        order_by(TBL_CURRENCY_HISTORY.re_version.desc()).first()

                    if ExchangRateObj:
                        ExchangRate = ExchangRateObj.revaluation_rate

                else:
                    ExchangRate	=	db.query(TBL_CURRENCY).get(Currency).revaluation_rate

        return ExchangRate

    except Exception as e:
        raise

def updateEODProgressing(moduleName='',desc='',total=0,completed=0,db=None):
    eod_pro_obj = db.query(TBL_EOD_PROGRESS).with_for_update().\
                  filter(TBL_EOD_PROGRESS.module_name==moduleName).first()
    
    if eod_pro_obj:
        eod_pro_obj.re_updated_at = datetime.now()
        
    if not eod_pro_obj:
        eod_pro_obj = TBL_EOD_PROGRESS()
        eod_pro_obj.re_created_at = datetime.now()
  
    eod_pro_obj.module_name      = moduleName
    eod_pro_obj.description      = desc
    eod_pro_obj.total_record     = total
    eod_pro_obj.completed_record = completed
    eod_pro_obj.is_completed     = False if total != completed or total == 0 else True
    
    db.add(eod_pro_obj)
    return True

def loadSystemSettingObj(db=None):
    try:
        return db.query(TBL_SYSTEM_SETTING).first()

    except Exception as e:
        raise

def getProductCost(warehouse_id, product_id, quantity, db=None):
    ss_obj = loadSystemSettingObj(db)
    if ss_obj.inventory_method == 'WAC':
        return getWAC(warehouse_id, product_id, quantity, db=db)

    elif ss_obj.inventory_method == 'FIFO':
        return getFIFO(warehouse_id, product_id, quantity, db=db)
        
    elif ss_obj.inventory_method == 'LIFO':
        return getLIFO(warehouse_id, product_id, quantity, db=db)

def getWAC(warehouse_id, product_id, quantity, db=None):
    try:
        avg_obj = db.query(TBL_WAREHOUSE_INVENTORY).\
            filter(TBL_WAREHOUSE_INVENTORY.warehouse_id==warehouse_id).\
            filter(TBL_WAREHOUSE_INVENTORY.product_id==product_id).\
            first()
            
        avg_cost = avg_obj.average_cost if avg_obj else 0
        
        obj = db.query(
                TBL_WAREHOUSE_INBOUND_ITEM.id,
                TBL_WAREHOUSE_INBOUND_ITEM.currency_id,
                TBL_WAREHOUSE_INBOUND_ITEM.exchange_rate,
                TBL_WAREHOUSE_INBOUND_ITEM.unit_cost,
                TBL_WAREHOUSE_INBOUND_ITEM.lcy_unit_cost,
                TBL_WAREHOUSE_INBOUND_ITEM.original_accepted_qty,
                TBL_WAREHOUSE_INBOUND_ITEM.sold_quantity,
                TBL_WAREHOUSE_INBOUND_ITEM.remain_quantity,
                TBL_WAREHOUSE_INBOUND_ITEM.is_foc,
                TBL_WAREHOUSE_INBOUND_ITEM.parent_id
            ).\
            join(TBL_WAREHOUSE_INBOUND, TBL_WAREHOUSE_INBOUND.id==TBL_WAREHOUSE_INBOUND_ITEM.parent_id).\
            filter(TBL_WAREHOUSE_INBOUND.warehouse_id==warehouse_id).\
            filter(TBL_WAREHOUSE_INBOUND_ITEM.product_id==product_id).\
            filter(TBL_WAREHOUSE_INBOUND_ITEM.original_accepted_qty>TBL_WAREHOUSE_INBOUND_ITEM.sold_quantity).\
            order_by(TBL_WAREHOUSE_INBOUND.received_date).\
            all()
        
        return getCostResponse(warehouse_id, product_id, quantity, obj, avg_cost)
        
    except Exception as e:
        raise

def getFIFO(warehouse_id, product_id, quantity, db=None):
    try:
        obj = db.query(
                TBL_WAREHOUSE_INBOUND_ITEM.id,
                TBL_WAREHOUSE_INBOUND_ITEM.currency_id,
                TBL_WAREHOUSE_INBOUND_ITEM.exchange_rate,
                TBL_WAREHOUSE_INBOUND_ITEM.unit_cost,
                TBL_WAREHOUSE_INBOUND_ITEM.lcy_unit_cost,
                TBL_WAREHOUSE_INBOUND_ITEM.original_accepted_qty,
                TBL_WAREHOUSE_INBOUND_ITEM.sold_quantity,
                TBL_WAREHOUSE_INBOUND_ITEM.remain_quantity,
                TBL_WAREHOUSE_INBOUND_ITEM.is_foc,
                TBL_WAREHOUSE_INBOUND_ITEM.parent_id
            ).\
            join(TBL_WAREHOUSE_INBOUND, TBL_WAREHOUSE_INBOUND.id==TBL_WAREHOUSE_INBOUND_ITEM.parent_id).\
            filter(TBL_WAREHOUSE_INBOUND.warehouse_id==warehouse_id).\
            filter(TBL_WAREHOUSE_INBOUND_ITEM.product_id==product_id).\
            filter(TBL_WAREHOUSE_INBOUND_ITEM.original_accepted_qty>TBL_WAREHOUSE_INBOUND_ITEM.sold_quantity).\
            order_by(TBL_WAREHOUSE_INBOUND.received_date).\
            all()
        
        return getCostResponse(warehouse_id, product_id, quantity, obj)

    except Exception as e:
        raise

def getLIFO(warehouse_id, product_id, quantity, db=None):
    try:
        obj = db.query(
                TBL_WAREHOUSE_INBOUND_ITEM.id,
                TBL_WAREHOUSE_INBOUND_ITEM.currency_id,
                TBL_WAREHOUSE_INBOUND_ITEM.exchange_rate,
                TBL_WAREHOUSE_INBOUND_ITEM.unit_cost,
                TBL_WAREHOUSE_INBOUND_ITEM.lcy_unit_cost,
                TBL_WAREHOUSE_INBOUND_ITEM.original_accepted_qty,
                TBL_WAREHOUSE_INBOUND_ITEM.sold_quantity,
                TBL_WAREHOUSE_INBOUND_ITEM.remain_quantity,
                TBL_WAREHOUSE_INBOUND_ITEM.is_foc,
                TBL_WAREHOUSE_INBOUND_ITEM.parent_id
            ).\
            join(TBL_WAREHOUSE_INBOUND, TBL_WAREHOUSE_INBOUND.id==TBL_WAREHOUSE_INBOUND_ITEM.parent_id).\
            filter(TBL_WAREHOUSE_INBOUND.warehouse_id==warehouse_id).\
            filter(TBL_WAREHOUSE_INBOUND_ITEM.product_id==product_id).\
            filter(TBL_WAREHOUSE_INBOUND_ITEM.original_accepted_qty>TBL_WAREHOUSE_INBOUND_ITEM.sold_quantity).\
            order_by(TBL_WAREHOUSE_INBOUND.received_date.desc()).\
            all()
        
        return getCostResponse(warehouse_id, product_id, quantity, obj)

    except Exception as e:
        raise
    
def getCostResponse(warehouse_id, product_id, quantity, obj, avg_cost=0):
    result = []
    if obj:
        for o in obj:
            if quantity <= o.original_accepted_qty - o.sold_quantity:
                lcy_unit_cost = avg_cost if avg_cost else o.lcy_unit_cost
                unit_cost = avg_cost * o.exchange_rate if avg_cost else o.unit_cost
                
                result.append({
                    'id'                 : o.id,
                    'currency_id'        : o.currency_id,
                    'unit_cost'          : unit_cost,
                    'lcy_unit_cost'      : lcy_unit_cost,
                    'total_cost'         : unit_cost * quantity,
                    'total_lcy_cost'     : lcy_unit_cost * quantity,
                    'quantity'           : o.original_accepted_qty,
                    'sold_quantity'      : o.sold_quantity,
                    'quantity_for_update': quantity,
                    'product_id'         : product_id,
                    'warehouse_id'       : warehouse_id,
                    'inbound_id'         : o.parent_id,
                    'is_foc'             : o.is_foc
                })
                break
            else:
                available_qty  = o.original_accepted_qty - o.sold_quantity
                quantity      -= available_qty
                lcy_unit_cost  = avg_cost if avg_cost else o.lcy_unit_cost
                unit_cost      = avg_cost * o.exchange_rate if avg_cost else o.unit_cost
                result.append({
                    'id'                 : o.id,
                    'currency_id'        : o.currency_id,
                    'unit_cost'          : unit_cost,
                    'lcy_unit_cost'      : lcy_unit_cost,
                    'total_cost'         : unit_cost * available_qty,
                    'total_lcy_cost'     : lcy_unit_cost * available_qty,
                    'quantity'           : o.original_accepted_qty,
                    'sold_quantity'      : o.sold_quantity,
                    'quantity_for_update': available_qty,
                    'product_id'         : product_id,
                    'warehouse_id'       : warehouse_id,
                    'inbound_id'         : o.parent_id,
                    'is_foc'             : o.is_foc
                })
    
    return result

def calculateWAC(warehouse_id, product_id, db=None):
    try:
        obj =   db.query(
                    (
                        func.sum(TBL_WAREHOUSE_INBOUND_ITEM.lcy_unit_cost*TBL_WAREHOUSE_INBOUND_ITEM.original_accepted_qty)/
                        func.sum(TBL_WAREHOUSE_INBOUND_ITEM.original_accepted_qty)
                    ).label('unit_cost'),
                ).\
                join(TBL_WAREHOUSE_INBOUND, TBL_WAREHOUSE_INBOUND_ITEM.parent_id==TBL_WAREHOUSE_INBOUND.id).\
                group_by(TBL_WAREHOUSE_INBOUND_ITEM.product_id).\
                filter(TBL_WAREHOUSE_INBOUND.warehouse_id==warehouse_id).\
                filter(TBL_WAREHOUSE_INBOUND_ITEM.product_id==product_id).\
                filter(TBL_WAREHOUSE_INBOUND_ITEM.original_accepted_qty>TBL_WAREHOUSE_INBOUND_ITEM.sold_quantity).\
                first()
   
        return obj.unit_cost if obj else 0

    except Exception as e:
        raise


def deductStoreInventory(store_id, product_id, unit_id, quantity, db=None):
    obj = db.query(TBL_STORE_INVENTORY).\
        filter(TBL_STORE_INVENTORY.store_id==store_id).\
        filter(TBL_STORE_INVENTORY.product_id==product_id).\
        filter(TBL_STORE_INVENTORY.unit_id==unit_id).\
        first()
        
    if obj:
        obj.quantity -= quantity
        db.add(obj)
        return True
    
    return False
    
def deductWarehouseInventory(warehouse_id, product_id, unit_id, quantity, db=None):
    try:
        obj = db.query(TBL_WAREHOUSE_INVENTORY).\
            filter(TBL_WAREHOUSE_INVENTORY.warehouse_id==warehouse_id).\
            filter(TBL_WAREHOUSE_INVENTORY.product_id==product_id).\
            first()
            
        if obj:
            obj.quantity -= quantity
            db.add(obj)
            return True

        return False

    except Exception as e:
        raise

def updateWarehouseInboundItem(inbound_id, product_id, id, quantity, db=None):
    try:
        obj = db.query(TBL_WAREHOUSE_INBOUND_ITEM).\
            filter(TBL_WAREHOUSE_INBOUND_ITEM.id==id).\
            filter(TBL_WAREHOUSE_INBOUND_ITEM.parent_id==inbound_id).\
            filter(TBL_WAREHOUSE_INBOUND_ITEM.product_id==product_id).\
            first()
        if obj:
            obj.sold_quantity += quantity
            db.add(obj)
            return True

        return False

    except Exception as e:
        raise
    
    
def updateWarehouseInboundItems(items, db=None):
    for item in items:
        obj = db.query(TBL_WAREHOUSE_INBOUND_ITEM).\
            filter(TBL_WAREHOUSE_INBOUND_ITEM.id==item.get('id')).\
            filter(TBL_WAREHOUSE_INBOUND_ITEM.parent_id==item.get('inbound_id')).\
            filter(TBL_WAREHOUSE_INBOUND_ITEM.product_id==item.get('product_id')).\
            first()
            
        if obj:
            obj.sold_quantity += item.get('quantity_for_update')
            obj.remain_quantity -= item.get('quantity_for_update')
            db.add(obj)
            
def recalculateInboundItemQuantity(items, db=None):
    for item in items:
        obj = db.query(TBL_WAREHOUSE_INBOUND_ITEM).\
            filter(TBL_WAREHOUSE_INBOUND_ITEM.id==item.get('id')).\
            filter(TBL_WAREHOUSE_INBOUND_ITEM.parent_id==item.get('inbound_id')).\
            filter(TBL_WAREHOUSE_INBOUND_ITEM.product_id==item.get('product_id')).\
            first()
            
        if obj:
            obj.sold_quantity -= item.get('quantity_for_update')
            obj.remain_quantity += item.get('quantity_for_update')
            db.add(obj)


def loadExcludedCOA(db=None):
    try:
        coa_list = []
        obj  = db.query(TBL_ACC_SETTING).first()
        if obj:
            coa_list.append(obj.income_summary_coa)
            coa_list.append(obj.current_year_profit_coa)
            coa_list.append(obj.retained_earning_coa)
            coa_list.append(obj.equivalent_coa)
            coa_list.append(obj.loss_on_exchange_coa)
            coa_list.append(obj.gain_on_exchange_coa)
            
        return coa_list

    except Exception as e:
        raise
    
    
def convert_packaging_unit(from_unit_id, to_unit_id='', quantity=0, db=None):
    try:
        f_unit_obj = db.query(TBL_UNIT).filter_by(id=from_unit_id).first()
        t_unit_obj = db.query(TBL_UNIT).filter_by(id=to_unit_id).first()
        all_units  = db.query(TBL_UNIT).filter_by(parent_id=f_unit_obj.parent_id).\
                     order_by(TBL_UNIT.value.desc()).all()
        qty  = quantity * f_unit_obj.value
        data = []
        for u in all_units:
            qty = qty % u.value
            v   = qty // u.value
            if v:
                data.append({
                    'unit_id' : u.id,
                    'unit_name' : u.name,
                    'value' : v
                })
                
        return data
                
    except Exception as e:
        raise
    
def push_eod_notification(data = None, msg = '', error=False):
    db = SessionLocal()
    try:
        server = os.getenv('APP_URL')
        system_date = str(loadSystemDate(db))
        system_setting = db.query(TBL_SYSTEM_SETTING).first()
        token = system_setting.telegram_bot_token
        chat_id = system_setting.telegram_chat_id
        
        formatted_msg = f"<b>Server: {server}</b>\n"
        formatted_msg += f"<b>Date : {system_date}</b>\n"
        formatted_msg += f"<b>{msg}</b>\n"
        
        if error:
            formatted_msg += f"<b>Error: {data}</b>\n"
        else:
            for record in data:
                formatted_msg += f"• {record['description']} {record['completed_record']} / {record['total_record']}\n"

        url = f"https://api.telegram.org/bot{token}/sendMessage?chat_id={chat_id}&text={formatted_msg}&parse_mode=html"
        
        response = requests.post(url)
        if response.status_code != 200:
            print(f"Telegram error: {response.text}")
        
    except Exception as e:
        db.rollback()
        eodLogger.error(f"Error in push_eod_notification: {str(e)}")

    finally:
        db.close()

def get_currency_rate(Currency, TransactionDate='', field='revaluation_rate', db=None):
    try:
        return getattr(get_currency_rate_obj(Currency, TransactionDate, db), field)
    except Exception as e:
        raise    
    
def get_currency_rate_obj(Currency, TransactionDate='', db=None):
    try:
        SystemDate = str(loadSystemDate(db))
        trans_date = SystemDate if TransactionDate == '' else str(TransactionDate)
    
        if SystemDate <= trans_date:
           return db.query(TBL_CURRENCY).get(Currency)

        else:
            obj	=	db.query(TBL_CURRENCY_HISTORY).\
                    filter(TBL_CURRENCY_HISTORY.system_date <= trans_date).\
                    filter(TBL_CURRENCY_HISTORY.id == Currency).\
                    order_by(
                        TBL_CURRENCY_HISTORY.system_date.desc(),
                        TBL_CURRENCY_HISTORY.re_version.desc()
                    ).first()

            if obj:
                return obj

            else:
                obj	=	db.query(TBL_CURRENCY_HISTORY).\
                        filter(TBL_CURRENCY_HISTORY.system_date > trans_date).\
                        filter(TBL_CURRENCY_HISTORY.id == Currency).\
                        order_by(TBL_CURRENCY_HISTORY.system_date.asc()).first()

                if obj:
                    obj	=	db.query(TBL_CURRENCY_HISTORY).\
                            filter(TBL_CURRENCY_HISTORY.system_date == obj.system_date).\
                            filter(TBL_CURRENCY_HISTORY.id == Currency).\
                            order_by(TBL_CURRENCY_HISTORY.re_version.desc()).first()

                    if obj:
                        return obj

        return db.query(TBL_CURRENCY).get(Currency)

    except Exception as e:
        raise        
    
def setting_sale_discount_status():
    db = SessionLocal()
    try:
        current_date = datetime.now()
        sale_discount = db.query(TBL_DISCOUNT). \
            filter(TBL_DISCOUNT.module_type == 'Sale'). \
            all()
            
        for discount in sale_discount:
            if not (discount.start_date <= current_date <= discount.end_date):
                discount.is_active = False
                
        updateEODProgressing('SettingSaleDiscountStatus', 'Setting Sale Discount Status', 1, 1, db)
        
        db.commit()
    except Exception as e:
        eodLogger.error(f"Error: {str(e)}")
        db.rollback()
        raise
    finally:
        db.close()
    
def unit_conversion(unit_id, qty, db=None):
    """
    Convert from the given unit downward to the smallest unit.

    :param unit_id: The starting unit ID.
    :param qty: The quantity in the smallest unit (Pcs).
    :return: A formatted string like '294 Cartons, 6 Pieces'
    """
    try:
        unit_obj = db.query(TBL_UNIT).filter_by(id=unit_id).first()
        if not unit_obj:
            return ""
        
        if qty <= 0:
            return f"0 {unit_obj.name}"

        # Get all units under the same parent that are smaller than or equal to the given unit
        all_units = db.query(TBL_UNIT).filter(
            TBL_UNIT.parent_id == unit_obj.parent_id,
            TBL_UNIT.value <= unit_obj.value
        ).order_by(TBL_UNIT.value.desc()).all()

        if not all_units:
            return ""

        data = []
        remaining_qty = qty  # Already in the smallest unit (Pcs)

        for u in all_units:
            unit_count = remaining_qty // u.value
            if unit_count > 0:
                unit_name = u.name.capitalize()
                if unit_count > 1 and not unit_name.endswith("s"):
                    unit_name += "s"  # Add 's' for plural

                data.append(f"{int(unit_count)} {unit_name}")
                remaining_qty -= unit_count * u.value

        formatted_result = ", ".join(data)
       
        return formatted_result

    except Exception as e:
        print(f"Error in unit_conversion: {e}")
        return ""
    
def get_number_of_unit_value(sale_order_id, db=None):
    sale_order_items = db.query(TBL_SALE_ORDER_ITEM) \
        .filter(TBL_SALE_ORDER_ITEM.parent_id == sale_order_id) \
        .all()
        
    num_of_cases = 0
    for item in sale_order_items:
        unit = db.query(TBL_UNIT) \
            .filter(
                TBL_UNIT.parent_id == item.packaging_unit_id,
                TBL_UNIT.for_load_calculation == True
            ) \
            .first()
    
        num_of_cases += item.original_quantity / unit.value if unit else 1
        
    return math.ceil(num_of_cases)




def getStoreProductCost(store_id, product_id, quantity, db=None):
    ss_obj = loadSystemSettingObj(db)
    if ss_obj.inventory_method == 'WAC':
        return getStoreWAC(store_id, product_id, quantity, db)

    elif ss_obj.inventory_method == 'FIFO':
        return getStoreFIFO(store_id, product_id, quantity, db)
        
    elif ss_obj.inventory_method == 'LIFO':
        return getStoreLIFO(store_id, product_id, quantity, db)

def getStoreWAC(store_id, product_id, quantity, db=None):
    try:
        avg_obj = db.query(TBL_STORE_INVENTORY).\
            filter(TBL_STORE_INVENTORY.store_id==store_id).\
            filter(TBL_STORE_INVENTORY.product_id==product_id).\
            first()
            
        avg_cost = avg_obj.average_cost if avg_obj else 0
        
        obj = db.query(
                TBL_STORE_INBOUND_ITEM.id,
                TBL_STORE_INBOUND_ITEM.currency_id,
                TBL_STORE_INBOUND_ITEM.exchange_rate,
                TBL_STORE_INBOUND_ITEM.unit_cost,
                TBL_STORE_INBOUND_ITEM.lcy_unit_cost,
                TBL_STORE_INBOUND_ITEM.original_accepted_qty,
                TBL_STORE_INBOUND_ITEM.sold_quantity,
                TBL_STORE_INBOUND_ITEM.remain_quantity,
                TBL_STORE_INBOUND_ITEM.is_foc,
                TBL_STORE_INBOUND_ITEM.parent_id
            ).\
            join(TBL_STORE_INBOUND, TBL_STORE_INBOUND.id==TBL_STORE_INBOUND_ITEM.parent_id).\
            filter(TBL_STORE_INBOUND.store_id==store_id).\
            filter(TBL_STORE_INBOUND.status=='Completed').\
            filter(TBL_STORE_INBOUND_ITEM.product_id==product_id).\
            filter(TBL_STORE_INBOUND_ITEM.original_accepted_qty>TBL_STORE_INBOUND_ITEM.sold_quantity).\
            order_by(TBL_STORE_INBOUND.received_date).\
            all()
        
        return getCostResponse(store_id, product_id, quantity, obj, avg_cost)
        
    except Exception as e:
        raise

def getStoreFIFO(store_id, product_id, quantity, db=None):
    try:
        obj = db.query(
                TBL_STORE_INBOUND_ITEM.id,
                TBL_STORE_INBOUND_ITEM.currency_id,
                TBL_STORE_INBOUND_ITEM.exchange_rate,
                TBL_STORE_INBOUND_ITEM.unit_cost,
                TBL_STORE_INBOUND_ITEM.lcy_unit_cost,
                TBL_STORE_INBOUND_ITEM.original_accepted_qty,
                TBL_STORE_INBOUND_ITEM.sold_quantity,
                TBL_STORE_INBOUND_ITEM.remain_quantity,
                TBL_STORE_INBOUND_ITEM.is_foc,
                TBL_STORE_INBOUND_ITEM.parent_id
            ).\
            join(TBL_STORE_INBOUND, TBL_STORE_INBOUND.id==TBL_STORE_INBOUND_ITEM.parent_id).\
            filter(TBL_STORE_INBOUND.store_id==store_id).\
            filter(TBL_STORE_INBOUND.status=='Completed').\
            filter(TBL_STORE_INBOUND_ITEM.product_id==product_id).\
            filter(TBL_STORE_INBOUND_ITEM.original_accepted_qty>TBL_STORE_INBOUND_ITEM.sold_quantity).\
            order_by(TBL_STORE_INBOUND.received_date).\
            all()
        
        return getStoreCostResponse(store_id, product_id, quantity, obj)

    except Exception as e:
        raise

def getStoreLIFO(store_id, product_id, quantity, db=None):
    try:
        obj = db.query(
                TBL_STORE_INBOUND_ITEM.id,
                TBL_STORE_INBOUND_ITEM.currency_id,
                TBL_STORE_INBOUND_ITEM.exchange_rate,
                TBL_STORE_INBOUND_ITEM.unit_cost,
                TBL_STORE_INBOUND_ITEM.lcy_unit_cost,
                TBL_STORE_INBOUND_ITEM.original_accepted_qty,
                TBL_STORE_INBOUND_ITEM.sold_quantity,
                TBL_STORE_INBOUND_ITEM.remain_quantity,
                TBL_STORE_INBOUND_ITEM.is_foc,
                TBL_STORE_INBOUND_ITEM.parent_id
            ).\
            join(TBL_STORE_INBOUND, TBL_STORE_INBOUND.id==TBL_STORE_INBOUND_ITEM.parent_id).\
            filter(TBL_STORE_INBOUND.store_id==store_id).\
            filter(TBL_STORE_INBOUND.status=='Completed').\
            filter(TBL_STORE_INBOUND_ITEM.product_id==product_id).\
            filter(TBL_STORE_INBOUND_ITEM.original_accepted_qty>TBL_STORE_INBOUND_ITEM.sold_quantity).\
            order_by(TBL_STORE_INBOUND.received_date.desc()).\
            all()
        
        return getStoreCostResponse(store_id, product_id, quantity, obj)

    except Exception as e:
        raise
    
def getStoreCostResponse(store_id, product_id, quantity, obj, avg_cost=0):
    result = []
    if obj:
        for o in obj:
            if quantity <= o.original_accepted_qty - o.sold_quantity:
                lcy_unit_cost = avg_cost if avg_cost else o.lcy_unit_cost
                unit_cost = avg_cost * o.exchange_rate if avg_cost else o.unit_cost
                
                result.append({
                    'id'                 : o.id,
                    'currency_id'        : o.currency_id,
                    'unit_cost'          : unit_cost,
                    'lcy_unit_cost'      : lcy_unit_cost,
                    'total_cost'         : unit_cost * quantity,
                    'total_lcy_cost'     : lcy_unit_cost * quantity,
                    'quantity'           : o.original_accepted_qty,
                    'sold_quantity'      : o.sold_quantity,
                    'quantity_for_update': quantity,
                    'product_id'         : product_id,
                    'store_id'           : store_id,
                    'inbound_id'         : o.parent_id,
                    'is_foc'             : o.is_foc
                })
                break
            else:
                available_qty  = o.original_accepted_qty - o.sold_quantity
                quantity      -= available_qty
                lcy_unit_cost  = avg_cost if avg_cost else o.lcy_unit_cost
                unit_cost      = avg_cost * o.exchange_rate if avg_cost else o.unit_cost
                result.append({
                    'id'                 : o.id,
                    'currency_id'        : o.currency_id,
                    'unit_cost'          : unit_cost,
                    'lcy_unit_cost'      : lcy_unit_cost,
                    'total_cost'         : unit_cost * available_qty,
                    'total_lcy_cost'     : lcy_unit_cost * available_qty,
                    'quantity'           : o.original_accepted_qty,
                    'sold_quantity'      : o.sold_quantity,
                    'quantity_for_update': available_qty,
                    'product_id'         : product_id,
                    'store_id'           : store_id,
                    'inbound_id'         : o.parent_id,
                    'is_foc'             : o.is_foc
                })
    
    return result

def calculateStoreWAC(store_id, product_id, db=None):
    try:
        obj =   db.query(
                    (
                        func.sum(TBL_STORE_INBOUND_ITEM.lcy_unit_cost*TBL_STORE_INBOUND_ITEM.original_accepted_qty)/
                        func.sum(TBL_STORE_INBOUND_ITEM.original_accepted_qty)
                    ).label('unit_cost'),
                ).\
                join(TBL_STORE_INBOUND, TBL_STORE_INBOUND_ITEM.parent_id==TBL_STORE_INBOUND.id).\
                group_by(TBL_STORE_INBOUND_ITEM.product_id).\
                filter(TBL_STORE_INBOUND.store_id==store_id).\
                filter(TBL_STORE_INBOUND.status=='Completed').\
                filter(TBL_STORE_INBOUND_ITEM.product_id==product_id).\
                filter(TBL_STORE_INBOUND_ITEM.original_accepted_qty>TBL_STORE_INBOUND_ITEM.sold_quantity).\
                first()
   
        return obj.unit_cost if obj else 0

    except Exception as e:
        raise


def deductStoreInventory(store_id, product_id, unit_id, quantity, db=None):
    obj = db.query(TBL_STORE_INVENTORY).\
        filter(TBL_STORE_INVENTORY.store_id==store_id).\
        filter(TBL_STORE_INVENTORY.product_id==product_id).\
        filter(TBL_STORE_INVENTORY.unit_id==unit_id).\
        first()
        
    if obj:
        obj.quantity -= quantity
        db.add(obj)
        return True
    
    return False
    

def updateStoreInboundItem(inbound_id, product_id, id, quantity, db=None):
    try:
        obj = db.query(TBL_STORE_INBOUND_ITEM).\
            filter(TBL_STORE_INBOUND_ITEM.id==id).\
            filter(TBL_STORE_INBOUND_ITEM.parent_id==inbound_id).\
            filter(TBL_STORE_INBOUND_ITEM.product_id==product_id).\
            first()
        if obj:
            obj.sold_quantity += quantity
            db.add(obj)
            return True

        return False

    except Exception as e:
        raise
    
    
def updateStoreInboundItems(items, db=None):
    for item in items:
        obj = db.query(TBL_STORE_INBOUND_ITEM).\
            filter(TBL_STORE_INBOUND_ITEM.id==item.get('id')).\
            filter(TBL_STORE_INBOUND_ITEM.parent_id==item.get('inbound_id')).\
            filter(TBL_STORE_INBOUND_ITEM.product_id==item.get('product_id')).\
            first()
            
        if obj:
            obj.sold_quantity += item.get('quantity_for_update')
            obj.remain_quantity -= item.get('quantity_for_update')
            db.add(obj)

