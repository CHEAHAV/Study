# import math
# import calendar
# from fastapi import Depends
# from datetime import datetime
# from dateutil.relativedelta import relativedelta

# from fastapi.responses import StreamingResponse
# from fastapi.encoders import jsonable_encoder
# from openpyxl.utils import get_column_letter
# from sqlalchemy import text
# from lib.excel_generator import ExcelGenerator
# from sqlalchemy.orm import aliased
# from ..warehouse_inventory.models import TBL_WAREHOUSE_INVENTORY
# from ..product.models import TBL_PRODUCT
# from ..unit.models import TBL_UNIT

# from core.security import User, get_current_active_user
# from lib.render_api import response_msg
# from main import app
# from core.db import db, engine
# from .tools import ToolCore
# import lib.helper as helper

# import pandas as pd

# tool = ToolCore

# @app.get("/api/v1/wb/inventory-report", tags=['Reports'])
# async def view_inventory_report(
#   branches: str = None,
#   product_id: str = "",
#   product_name: str = "",
#   code_case: str = "",
#   barcode: str = "",
#   page: int = 1,
#   size: int = 10,
#   lang: str = "",
#   current_user: User = Depends(get_current_active_user),
# ):
#     lang = lang if lang else current_user.language
#     branch = current_user.working_branch
#     company_data = tool.get_company_data(branch)

#     # Get Main data
#     list_dict = get_inventory_data(current_user,
#                                 branches,
#                                 product_id,
#                                 product_name,
#                                 code_case,
#                                 barcode,
#                                 page,
#                                 size,
#                                 lang,
#                                 )
#     total = list_dict['num_data']
#     data_df = list_dict['data_df']

#     total_page = math.ceil(total / size)
#     footer_dict = {}
#     return response_msg(
#       status = True,
#       code   = 200,
#       title  = 'Inventory Report',
#       msg    = 'Data retrieved successful',
#       error  = {},
#       data   = {
#         "list_result": jsonable_encoder(data_df.to_dict(orient="records")),
#         "header_info": company_data,
#         "footer_info": footer_dict,
#         "title": "MASTER OL REPORT",
#         "meta_data": {
#           "total": total,
#           "total_page": total_page,
#           "current_page": page,
#           "size": size
#         }
#       }
#     )

# @app.get("/api/v1/wb/inventory-report/download_excel/", tags=['Reports'])
# async def download_inventory_report(
#     branches: str = None,
#     product_id: str = "",
#     product_name: str = "",
#     code_case: str = "",
#     barcode: str = "",
#     page: int = 1,
#     size: int = 10000,
#     lang: str = "",
#     current_user: User = Depends(get_current_active_user),
# ):
#     lang = lang if lang else current_user.language

#     # Get inventory data
#     list_dict = get_inventory_data(
#         current_user,
#         branches,
#         product_id,
#         product_name,
#         code_case,
#         barcode,
#         page,
#         size,
#         lang,
#     )
#     df = list_dict['data_df']
#     system_date = list_dict['system_date']

#     # Rename the columns with actual month names like so_Jan, po_Feb
#     df, rename_map = rename_month_columns(df, system_date)
#     # Now your df.columns will have actual month names and ready for Excel
#     report_header_list = df.columns.str.replace('_', ' ').str.title()

#     # Rebuild the mapping for the column headers
#     column_mapping = {}
#     for orig_col, formatted_col in zip(df.columns, report_header_list):
#         if orig_col.startswith('so_'):
#             new_col = orig_col.replace('so_', '').title()
#         elif orig_col.startswith('po_'):
#             new_col = orig_col.replace('po_', ' ').title()
#         else:
#             new_col = formatted_col
#         column_mapping[orig_col] = new_col

#     title_report = "Inventory Report"
#     excel_gen = ExcelGenerator("inventory_report.xlsx")
#     excel_gen.add_sheet(title_report)
#     excel_gen.set_title(title_report, merge_range="A1:G1", sheet_name=title_report)

#     # Identify sales and purchase columns dynamically
#     so_columns = [col for col in df.columns if col.startswith('so_')]
#     po_columns = [col for col in df.columns if col.startswith('po_')]

#     # Determine their positions
#     so_start_col_index = 8
#     po_start_col_index = so_start_col_index + len(so_columns)

#     # Merge ranges
#     so_range = get_merge_range(so_start_col_index, len(so_columns))
#     po_range = get_merge_range(po_start_col_index, len(po_columns))

#     # Set merged titles
#     excel_gen.set_title('Sale Order (CS)', merge_range=so_range, sheet_name=title_report)
#     excel_gen.set_title('Purchase Order (CS)', merge_range=po_range, sheet_name=title_report)

#     # Set column headers and rows
#     excel_gen.set_header(report_header_list, sheet_name=title_report)
#     excel_gen.add_dynamic_rows(jsonable_encoder(df.to_dict(orient="records")), column_mapping, sheet_name=title_report)

#     # Generate and stream the Excel file
#     excel_file = excel_gen.get_excel_file()
#     return StreamingResponse(
#         excel_file,
#         media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
#         headers={"Content-Disposition": "attachment; filename=inventory_report.xlsx"}
#     )

# def get_inventory_data(
#     current_user: object,
#     branches: str = "",
#     product_id: str = "",
#     product_name: str = "",
#     code_case: str = "",
#     barcode: str = "",
#     page: int = 1,
#     size: int = 10,
#     lang: str = ""
# ):
#     filters = []
#     if not branches:
#         branches = [current_user.working_branch]
#     else:
#         branches = branches.split(',')

#     access_branches = current_user.access_branches.split(',')
#     accessible_branch = [x for x in branches if x in access_branches]

#     Product = aliased(TBL_PRODUCT)
#     Inventory = aliased(TBL_WAREHOUSE_INVENTORY)
#     Unit = aliased(TBL_UNIT)
#     # Filter for Product ID
#     if product_id:
#         list_product_id = product_id.split(',')
#         filters.append(Product.id.in_(list_product_id))

#     # Filter for Product Name
#     if product_name:
#         filters.append(Product.name.like(f"%{product_name}%"))

#     # Filter for Code Case (CTN Barcode)
#     if code_case:
#         filters.append(Product.ctn_barcode.like(f"%{code_case}%"))

#     # Filter for Barcode
#     if barcode:
#         filters.append(Product.barcode.like(f"%{barcode}%"))

#     data_obj = (
#         db.query(
#             Inventory.product_id,
#             Product.name.label("product_name"),
#             Product.ctn_barcode.label("code_case"),
#             Product.barcode,
#             Unit.value.label("uom"),
#             (Inventory.quantity/Unit.value).label("inventory_remaining_cs"),
#             (Inventory.quantity).label("inventory_remaining_pcs")
#         )
#         .join(Product, Inventory.product_id == Product.id)
#         .outerjoin(Unit, Inventory.packaging_unit_id == Unit.parent_id)
#         .filter(Unit.for_load_calculation == True)
#         .filter(Inventory.warehouse_id.in_(accessible_branch))
#         .filter(*filters)
#     )

#     # Query to get sales orders and FOC sales aggregated by month
#     system_date = str(helper.loadSystemDate(db))
#     format_date = datetime.strptime(system_date, "%Y-%m-%d")

#     # Generate the last 3 (year, month) tuples including current
#     last_3_ym = [(format_date - relativedelta(months=i)).strftime("%Y-%m") for i in reversed(range(3))]
#     last_3_pairs = [(int(ym.split('-')[0]), int(ym.split('-')[1])) for ym in last_3_ym]

#     sales_query = text("""
#         SELECT 
#             s.product_id,
#             EXTRACT(YEAR FROM so.date) AS sale_year,
#             EXTRACT(MONTH FROM so.date) AS sale_month,
#             (SUM(s.quantity)/unit.value) AS total_quantity
#         FROM (
#             SELECT s.product_id, s.parent_id, (s.quantity * unit.value) as "quantity", s.packaging_unit_id FROM tbl_sale_order_item s
# 			JOIN tbl_unit unit ON unit.id = s.unit_id
#             UNION ALL
#             SELECT sf.product_id, sf.parent_id, (sf.quantity * unit.value) as "quantity", sf.packaging_unit_id FROM tbl_sale_order_foc_item sf
# 			JOIN tbl_unit unit ON unit.id = sf.unit_id
#         ) s
#         JOIN tbl_sale_order so ON s.parent_id = so.id
# 		JOIN tbl_unit unit ON unit.parent_id = s.packaging_unit_id
#         WHERE (EXTRACT(YEAR FROM so.date), EXTRACT(MONTH FROM so.date)) IN :year_months
#         AND unit.for_load_calculation IS True
#         GROUP BY s.product_id, sale_year, sale_month, unit.value
#     """)

#     purchase_query = text("""
#         SELECT 
#             pi.product_id,
#             EXTRACT(YEAR FROM p.date) AS purchase_year,
#             EXTRACT(MONTH FROM p.date) AS purchase_month,
#             (SUM(pi.quantity)/unit.value) AS total_quantity
#         FROM (
#             SELECT 
#                 spi.product_id, 
#                 spi.parent_id,
#                 (spi.quantity * unit.value) as "quantity", 
#                 spi.packaging_unit_id
#             FROM tbl_purchase_item spi
#             JOIN tbl_unit unit on unit.id = spi.unit_id

#             UNION ALL

#             SELECT 
#                 spfi.product_id, 
#                 spfi.parent_id,
#                 (spfi.quantity * unit.value) as "quantity", 
#                 spfi.packaging_unit_id
#             FROM tbl_purchase_foc_item spfi
#             JOIN tbl_unit unit on unit.id = spfi.unit_id
#         ) pi
#         JOIN tbl_purchase p ON pi.parent_id = p.id
# 		JOIN tbl_unit unit ON unit.parent_id = pi.packaging_unit_id
#         WHERE (EXTRACT(YEAR FROM p.date), EXTRACT(MONTH FROM p.date)) IN :year_months
#         AND unit.for_load_calculation IS True
#         GROUP BY pi.product_id, purchase_year, purchase_month, unit.value
#     """)

#     df_sales = pd.read_sql(sales_query, engine, params={"year_months": tuple(last_3_pairs)})
#     df_purchase = pd.read_sql(purchase_query, engine, params={"year_months": tuple(last_3_pairs)})

#     # Pagination: Fetching data with limit and offset
#     num_data = data_obj.count()  # Count the total rows
#     data_obj = data_obj.limit(size).offset((page - 1) * size)
#     my_df = pd.read_sql(data_obj.statement, engine)

#     # Rebuild column maps with year-month
#     sales_col_map = {
#         (year, month): f"so_m{i + 1}"
#         for i, (year, month) in enumerate(last_3_pairs)
#     }
#     purchase_col_map = {
#         (year, month): f"po_m{i + 1}"
#         for i, (year, month) in enumerate(last_3_pairs)
#     }

#     df_sales["sale_year_month"] = list(zip(df_sales["sale_year"].astype(int), df_sales["sale_month"].astype(int)))
#     df_purchase["purchase_year_month"] = list(
#         zip(df_purchase["purchase_year"].astype(int), df_purchase["purchase_month"].astype(int)))

#     # Pivot
#     df_sales_pivot = df_sales.pivot(index="product_id", columns="sale_year_month", values="total_quantity").fillna(0)
#     df_purchase_pivot = df_purchase.pivot(index="product_id", columns="purchase_year_month",
#                                           values="total_quantity").fillna(0)

#     # Rename columns
#     df_sales_pivot = df_sales_pivot.rename(columns=sales_col_map)
#     df_purchase_pivot = df_purchase_pivot.rename(columns=purchase_col_map)

#     # Fill missing columns
#     for col in ["so_m1", "so_m2", "so_m3"]:
#         if col not in df_sales_pivot.columns:
#             df_sales_pivot[col] = 0

#     for col in ["po_m1", "po_m2", "po_m3"]:
#         if col not in df_purchase_pivot.columns:
#             df_purchase_pivot[col] = 0

#     # Sort columns
#     df_sales_pivot = df_sales_pivot[["so_m1", "so_m2", "so_m3"]]
#     df_purchase_pivot = df_purchase_pivot[["po_m1", "po_m2", "po_m3"]]

#     # Merge back into main dataframe
#     my_df = my_df.merge(df_sales_pivot, on="product_id", how="left").fillna(0)
#     my_df = my_df.merge(df_purchase_pivot, on="product_id", how="left").fillna(0)

#     print(f"\n\n my_df: \n{my_df}")
#     my_df = my_df.fillna('')

#     result_dist = {
#         'data_df': my_df,
#         'num_data': num_data,
#         'system_date': system_date,
#     }

#     return result_dist

# def get_merge_range(start_col_index: int, num_cols: int, row: int = 1) -> str:
#     start_col = get_column_letter(start_col_index)
#     end_col = get_column_letter(start_col_index + num_cols - 1)
#     return f"{start_col}{row}:{end_col}{row}"

# # Helper to get the last 3 month names (e.g. ['Jan', 'Feb', 'Mar'])
# def get_last_3_month_names(reference_date: str):
#     reference_date = datetime.strptime(reference_date, "%Y-%m-%d")
#     months = []
#     for i in range(2, -1, -1):  # 2,1,0
#         month = (reference_date.month - i - 1) % 12 + 1
#         year = reference_date.year if reference_date.month - i > 0 else reference_date.year - 1
#         months.append(calendar.month_abbr[month])
#     return months

# # Rename DataFrame columns based on month names
# def rename_month_columns(df, reference_date: str):
#     month_names = get_last_3_month_names(reference_date)
#     rename_map = {}

#     for i, month in enumerate(month_names, start=1):
#         rename_map[f'so_m{i}'] = f'so_{month}'
#         rename_map[f'po_m{i}'] = f'po_{month}'

#     return df.rename(columns=rename_map), rename_map