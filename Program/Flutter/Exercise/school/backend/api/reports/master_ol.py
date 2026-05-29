# import math
# from enum import Enum
# from typing import Optional
# from fastapi import Depends
# from fastapi.responses import StreamingResponse
# from fastapi.encoders import jsonable_encoder
# from sqlalchemy import case, func
# from lib.excel_generator import ExcelGenerator
# from sqlalchemy.orm import aliased
# from ..customer.models import TBL_CUSTOMER_RECEIVING_ADDRESS
# from ..outlet_type.models import TBL_OUTLET_TYPE
# from ..employee.models import TBL_EMPLOYEE
# from ..province.models import TBL_PROVINCE
# from ..district.models import TBL_DISTRICT
# from ..commune.models import TBL_COMMUNE
# from ..village.models import TBL_VILLAGE

# from core.security import User, get_current_active_user
# from lib.render_api import response_msg
# from main import app
# from core.db import db, engine
# from .tools import ToolCore

# import pandas as pd
# import numpy as np
# from core.lib import render_address

# tool = ToolCore

# class Status(str, Enum):
#     active = "active"
#     inactive = "inactive"

# @app.get("/api/v1/wb/master-ol-report", tags=['Reports'])
# async def view_master_ol_report(
#   branches: str = None,
#   outlet_code: str = "",
#   outlet_name: str = "",
#   outlet_type: str = "",
#   outlet_sub_type: str = "",
#   salesman_id: str = "",
#   status: Optional[Status] = None,
#   created_date: str = "",
#   page: int = 1,
#   size: int = 10,
#   lang: str = "",
#   current_user: User = Depends(get_current_active_user),
# ):
#     lang = lang if lang else current_user.language
#     branch = current_user.working_branch
#     company_data = tool.get_company_data(branch)

#     # Get Main data
#     list_dict = get_outlet_data(current_user,
#                                 branches,
#                                 outlet_code,
#                                 outlet_name,
#                                 outlet_type,
#                                 outlet_sub_type,
#                                 salesman_id,
#                                 status,
#                                 created_date,
#                                 page,
#                                 size,
#                                 lang)
#     total = list_dict['num_data']
#     data_df = list_dict['data_df']

#     total_page = math.ceil(total / size)
#     footer_dict = {}
#     return response_msg(
#       status = True,
#       code   = 200,
#       title  = 'Master OL Report',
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

# @app.get("/api/v1/wb/master-ol-report/download_excel/", tags=['Reports'])
# async def download_master_ol_report(
#   branches: str = None,
#   outlet_code: str = "",
#   outlet_name: str = "",
#   outlet_type: str = "",
#   outlet_sub_type: str = "",
#   salesman_id: str = "",
#   status: Optional[Status] = None,
#   created_date: str = "",
#   page: int = 1,
#   size: int = 10000,
#   lang: str = "",
#   current_user: User = Depends(get_current_active_user),
# ):

#     lang = lang if lang else current_user.language
#     # Get Main data
#     list_dict = get_outlet_data(current_user,
#                                 branches,
#                                 outlet_code,
#                                 outlet_name,
#                                 outlet_type,
#                                 outlet_sub_type,
#                                 salesman_id,
#                                 status,
#                                 created_date,
#                                 page,
#                                 size,
#                                 lang)
#     df = list_dict['data_df']

#     # Extract report header
#     report_header_list = df.columns.str.replace('_', ' ').str.title()

#     # Alternative method
#     column_mapping = {}
#     for orig_col, formatted_col in zip(df.columns, report_header_list):
#         column_mapping[orig_col] = formatted_col

#     title_report = "Master OL Report"
#     excel_gen = ExcelGenerator("master_ol_report.xlsx")

#     # Add multiple sheets
#     excel_gen.add_sheet(title_report)

#     # Set title for the sheet
#     excel_gen.set_title(title_report, merge_range="A1:J1", sheet_name=title_report)

#     # Add headers
#     excel_gen.set_header(report_header_list, sheet_name=title_report)
#     excel_gen.add_dynamic_rows(jsonable_encoder(df.to_dict(orient="records")), column_mapping, sheet_name=title_report)

#     # Or Get Excel file for API response (in-memory)
#     excel_file = excel_gen.get_excel_file()

#     # Return the Excel file as a streaming response
#     return StreamingResponse(
#       excel_file,
#       media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
#       headers={"Content-Disposition": "attachment; filename=master_ol_report.xlsx"}
#     )

# def get_outlet_data(
#     current_user: object,
#     branches: str = "",
#     outlet_code: str = "",
#     outlet_name: str = "",
#     outlet_type: str = "",
#     outlet_sub_type: str = "",
#     salesman_id: str = "",
#     status: Optional[Status] = None,
#     created_date: str = "",
#     page: int = 1,
#     size: int = 10,
#     lang: str = ''
# ):
#     filters = []
#     if not branches:
#         branches = [current_user.working_branch]
#     else:
#         branches = branches.split(',')

#     access_branches = current_user.access_branches.split(',')
#     accessible_branch = [x for x in branches if x in access_branches]

#     # filter sale man
#     if salesman_id:
#         list_saleman_id = salesman_id.split(',')
#         filters.append(TBL_CUSTOMER_RECEIVING_ADDRESS.salesman_id.in_(list_saleman_id))
#     # filter outlet
#     if outlet_code:
#         list_outlet = outlet_code.split(',')
#         filters.append(TBL_CUSTOMER_RECEIVING_ADDRESS.id.in_(list_outlet))

#     if outlet_name:
#         filters.append(TBL_CUSTOMER_RECEIVING_ADDRESS.outlet_name.like(f"%{outlet_name}%"))

#     if outlet_type:
#         list_ol_type = outlet_type.split(',')
#         filters.append(TBL_CUSTOMER_RECEIVING_ADDRESS.outlet_type_id.in_(list_ol_type))

#     if outlet_sub_type:
#         list_ol_sub_type = outlet_sub_type.split(',')
#         filters.append(TBL_CUSTOMER_RECEIVING_ADDRESS.sub_outlet_type_id.in_(list_ol_sub_type))

#     # filter active
#     status_filters = {
#         'active': TBL_CUSTOMER_RECEIVING_ADDRESS.active == True,
#         'inactive': TBL_CUSTOMER_RECEIVING_ADDRESS.active == False
#     }
#     if status:
#         filters.append(status_filters[status.value])

#     # filter transaction date
#     if created_date:
#         tran_date = str(created_date).split(',')
#         if len(tran_date) == 2:
#             filters.append(TBL_CUSTOMER_RECEIVING_ADDRESS.created_date.between(tran_date[0], tran_date[1]))
#         else:
#             actual_date = tran_date[0]
#             first_day = actual_date[:8] + "01"
#             filters.append(TBL_CUSTOMER_RECEIVING_ADDRESS.created_date.between(first_day, actual_date))

#     OLT = aliased(TBL_OUTLET_TYPE)
#     data_obj = db.query(
#         TBL_CUSTOMER_RECEIVING_ADDRESS.id.label('outlet_code'),
#         TBL_CUSTOMER_RECEIVING_ADDRESS.outlet_name.label('name'),
#         case([(TBL_CUSTOMER_RECEIVING_ADDRESS.active == True, 'Active'),
#               (TBL_CUSTOMER_RECEIVING_ADDRESS.active == False, 'Inactive')],else_= '').label('status'),
#         TBL_OUTLET_TYPE.name.label('outlet_type_description'),
#         OLT.name.label('outlet_sub_type_description'),
#         TBL_CUSTOMER_RECEIVING_ADDRESS.salesman_id.label('salesman_code'),
#         func.concat(TBL_EMPLOYEE.last_name, ' ', TBL_EMPLOYEE.first_name).label('salesman_name'),
#         TBL_CUSTOMER_RECEIVING_ADDRESS.created_date,
#         TBL_PROVINCE.name.label("province"),
#         TBL_DISTRICT.name.label("district"),
#         TBL_COMMUNE.name.label("commune"),
#         TBL_VILLAGE.name.label("village"),
#         TBL_CUSTOMER_RECEIVING_ADDRESS.street_no,
#         TBL_CUSTOMER_RECEIVING_ADDRESS.house_no,
#         TBL_CUSTOMER_RECEIVING_ADDRESS.phone_number.label('phone'),
#     ).outerjoin(TBL_EMPLOYEE, TBL_EMPLOYEE.id == TBL_CUSTOMER_RECEIVING_ADDRESS.salesman_id) \
#     .outerjoin(TBL_OUTLET_TYPE, TBL_OUTLET_TYPE.id == TBL_CUSTOMER_RECEIVING_ADDRESS.outlet_type_id) \
#     .outerjoin(OLT, OLT.id == TBL_CUSTOMER_RECEIVING_ADDRESS.sub_outlet_type_id) \
#     .outerjoin(TBL_PROVINCE, TBL_PROVINCE.id == TBL_CUSTOMER_RECEIVING_ADDRESS.province_id) \
#     .outerjoin(TBL_DISTRICT, TBL_DISTRICT.id == TBL_CUSTOMER_RECEIVING_ADDRESS.district_id) \
#     .outerjoin(TBL_COMMUNE, TBL_COMMUNE.id == TBL_CUSTOMER_RECEIVING_ADDRESS.commune_id) \
#     .outerjoin(TBL_VILLAGE, TBL_VILLAGE.id == TBL_CUSTOMER_RECEIVING_ADDRESS.village_id) \
#     .filter(TBL_CUSTOMER_RECEIVING_ADDRESS.branch_id.in_(accessible_branch)) \
#     .filter(*filters)

#     num_data = data_obj.count()
#     data_obj = data_obj.limit(size).offset((page - 1) * size)
#     my_df = pd.read_sql(data_obj.statement, engine)

#     # Format column
#     exec_func_address = np.vectorize(render_address, otypes=[str])
#     my_df = my_df.fillna('')

#     result_dist = {
#         'data_df': my_df,
#         'num_data': num_data
#     }

#     return result_dist