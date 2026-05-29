# from main import app
# from lib.render_api import response_msg
# from core.db import db
# import pandas as pd
# from fastapi.encoders import jsonable_encoder
# from fastapi import Depends
# from core.security import User, get_current_active_user
# import math
# import lib.helper as helper
# from lib.excel_generator import ExcelGenerator
# from fastapi.responses import StreamingResponse

# # Import models
# from api.product.models import TBL_PRODUCT
# from api.sale.models import *
# from api.unit.models import TBL_UNIT
# from api.sale_payment.models import *

# # Sqlalchemy 
# from sqlalchemy import func, case, Integer
# from sqlalchemy.orm import aliased

# def get_uom(product_id):
#   product = db.query(TBL_PRODUCT.packaging_unit_id).filter_by(id=product_id).first()
#   if not product:
#     return ""

#   base_unit = db.query(TBL_UNIT).filter(
#     TBL_UNIT.parent_id == product.packaging_unit_id,
#     TBL_UNIT.for_load_calculation.is_(True)
#   ).first()

#   return base_unit.value if base_unit else ""


# def get_qty_as_carton(product_id, quantity_as_pcs):
#   product = db.query(TBL_PRODUCT.packaging_unit_id).filter_by(id=product_id).first()
#   if not product:
#     return ""

#   base_unit = db.query(TBL_UNIT).filter(
#     TBL_UNIT.parent_id == product.packaging_unit_id,
#     TBL_UNIT.for_load_calculation.is_(True)
#   ).first()

#   if not base_unit:
#     return ""

#   return helper.unit_conversion(base_unit.id, quantity_as_pcs, db=db)

# def get_invoice_item_obj(sale_payment_id: str = None):
    
#     si = aliased(TBL_SALE_ORDER_ITEM)
#     sfi = aliased(TBL_SALE_ORDER_FOC_ITEM)
#     pro = aliased(TBL_PRODUCT)
#     unit = aliased(TBL_UNIT)

#     sale_payment_id = sale_payment_id.split(',')

#     sale_order_ids = [row.sale_order_id for row in db.query(TBL_SALE_PAYMENT.sale_order_id).filter(TBL_SALE_PAYMENT.id.in_(sale_payment_id)).all()]
  
#     si_subquery = db.query(
#                         si.product_id.label("product_id"),
#                         (si.quantity * unit.value).label('quantity_as_pcs')
#                       )\
#                       .select_from(si)\
#                       .outerjoin(unit, unit.id == si.unit_id)\
#                       .filter(si.parent_id.in_(sale_order_ids))\
#                       .subquery()

#     sfi_subquery = db.query(
#                         sfi.product_id.label("product_id"),
#                         (sfi.quantity * unit.value).label('quantity_as_pcs')
#                       )\
#                       .select_from(sfi)\
#                       .outerjoin(unit, unit.id == sfi.unit_id)\
#                       .filter(sfi.parent_id.in_(sale_order_ids))\
#                       .subquery()

#     item_subquery = db.query(
#                         func.coalesce(si_subquery.c.product_id, sfi_subquery.c.product_id).label("product_id"),
#                         (func.coalesce(si_subquery.c.quantity_as_pcs, 0) + func.coalesce(sfi_subquery.c.quantity_as_pcs, 0)).label('quantity_as_pcs')
#                       )\
#                       .select_from(si_subquery)\
#                       .outerjoin(sfi_subquery, si_subquery.c.product_id == sfi_subquery.c.product_id)\
#                       .subquery()

#     invoice_item_obj = db.query(
#                             item_subquery.c.product_id,
#                             pro.name.label("product_name"),
#                             pro.barcode.label("barcode"),
#                             pro.ctn_barcode.label("ctn_barcode"),
#                             func.sum(item_subquery.c.quantity_as_pcs).label("quantity_as_pcs")
#                           )\
#                           .select_from(item_subquery)\
#                           .outerjoin(pro, pro.id == item_subquery.c.product_id)\
#                           .group_by(item_subquery.c.product_id, pro.name, pro.barcode, pro.ctn_barcode)\
#                           .order_by(item_subquery.c.product_id)

#     return invoice_item_obj

# @app.get('/api/v1/wb/invoice-item-report', tags=['Reports'])
# async def invoice_item_report(
#   sale_payment_id: str = None,
#   page: int = 1,
#   size: int = 10,
#   current_user: User = Depends(get_current_active_user)):
#     total = 0
#     total_page = 0
#     list_result = []

#     if sale_payment_id:
#       data_obj = get_invoice_item_obj(sale_payment_id)
#       total = data_obj.count()

#       # handle pagination
#       data_obj = data_obj.limit(size).offset((page - 1) * size) 
#       df = pd.DataFrame(data_obj)

#       df['uom'] = df['product_id'].apply(get_uom)
#       df['quantity_as_carton'] = df.apply(lambda row: get_qty_as_carton(row['product_id'], row['quantity_as_pcs']), axis=1)

#       total_page = math.ceil(total / size)
#       list_result = jsonable_encoder(df.to_dict(orient="records"))
#     return response_msg(
#       status = True,
#       code   = 200,
#       title  = 'Invoice Item Report',
#       msg    = 'Data retrieved successful',
#       error  = {},
#       data   = {
#         "list_result": list_result,
#         "title": "INVOICE ITEM REPORT",
#         'total' : total,
#         'total_page' : total_page,
#         'current_page' : page,
#         'size' : size,
#       }
#     )

# @app.get("/api/v1/wb/invoice-item-report/download_excel/", tags=['Sale Order'])
# async def download_sale_order_report(
#   sale_payment_id: str = None,
#   page: int = 1,
#   size: int = 10,
#   current_user: User = Depends(get_current_active_user)
# ):
  
#   try:
#     if not sale_payment_id: 
#       raise "Invoice ID is required!"

#     data_obj = get_invoice_item_obj(sale_payment_id)
#     total = data_obj.count()

#     # handle pagination 
#     df = pd.DataFrame(data_obj)
    
#     df['uom'] = df['product_id'].apply(get_uom)
#     df['quantity_as_carton'] = df.apply(lambda row: get_qty_as_carton(row['product_id'], row['quantity_as_pcs']), axis=1)

#     title_report = "Invoice Item Report"
#     excel_gen = ExcelGenerator("invoice_item_report.xlsx")

#     # Add multiple sheets
#     excel_gen.add_sheet(title_report)

#     # Set headers for "Sales"
#     sale_order_headers = [
#       "Product ID", "Product Name", "Barcode", "CTN Barcode", "UOM",
#       "Quantity As Carton", "Quantity As Pcs"
#     ]
    
#     # Add dynamic data to "Inventory" using column mapping
#     sale_order_column_mapping = {
#       "product_id": "Product ID",
#       "product_name": "Product Name",
#       "barcode": "Barcode",
#       "ctn_barcode": "CTN Barcode",
#       "uom": "UOM",
#       "quantity_as_carton": "Quantity As Carton",
#       "quantity_as_pcs": "Quantity As Pcs",
#     }

#     # Set title for the sheet
#     merge_range = f"A1:{chr(65 + len(sale_order_headers) - 1)}1"
#     excel_gen.set_title(title_report, merge_range=merge_range, sheet_name=title_report)
    
#     # Add headers    
#     excel_gen.set_header(sale_order_headers, sheet_name=title_report)
#     excel_gen.add_dynamic_rows(jsonable_encoder(df.to_dict(orient="records")), sale_order_column_mapping, sheet_name=title_report)
    
#     # Or Get Excel file for API response (in-memory)
#     excel_file = excel_gen.get_excel_file()

#     # Return the Excel file as a streaming response
#     return StreamingResponse(
#       excel_file,
#       media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
#       headers={"Content-Disposition": "attachment; filename=invoice_item_report.xlsx"}
#     )

#   except Exception as e:
#     raise e

#   finally:
#     db.close()