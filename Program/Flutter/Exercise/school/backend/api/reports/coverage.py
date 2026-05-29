# import math
# from fastapi import Depends
# from fastapi.responses import StreamingResponse
# from fastapi.encoders import jsonable_encoder
# from sqlalchemy import func, and_
# from sqlalchemy.types import Text, Integer  # Import the Text type
# from lib.excel_generator import ExcelGenerator
# from sqlalchemy.orm import aliased
# from ..province.models import TBL_PROVINCE  # Hypothetical table for provinces
# from ..district.models import TBL_DISTRICT  # Hypothetical table for districts
# from ..commune.models import TBL_COMMUNE    # Hypothetical table for communes
# from ..customer.models import TBL_CUSTOMER_RECEIVING_ADDRESS
# from ..customer_depot_setting.models import TBL_CUSTOMER_DEPOT_SETTING

# from core.security import User, get_current_active_user
# from lib.render_api import response_msg
# from main import app
# from core.db import db, engine
# from .tools import ToolCore

# import pandas as pd

# tool = ToolCore

# @app.get("/api/v1/wb/coverage-report", tags=['Reports'])
# async def view_coverage_report(
#     province_id: str = "",
#     district_id: str = "",
#     commune_id: str = "",
#     hide_zero_outlet: bool = False,
#     page: int = 1,
#     size: int = 10,
#     lang: str = "",
#     current_user: User = Depends(get_current_active_user),
# ):
#     lang = lang if lang else current_user.language
#     branch = current_user.working_branch
#     company_data = tool.get_company_data(branch)

#     # Get Main data
#     list_dict = get_coverage_data(
#         current_user,
#         province_id,
#         district_id,
#         commune_id,
#         hide_zero_outlet,
#         page,
#         size,
#         lang
#     )
#     total = list_dict['num_data']
#     data_df = list_dict['data_df']

#     total_page = math.ceil(total / size)
#     footer_dict = {}
#     return response_msg(
#         status=True,
#         code=200,
#         title='Coverage Report',
#         msg='Data retrieved successful',
#         error={},
#         data={
#             "list_result": jsonable_encoder(data_df.to_dict(orient="records")),
#             "header_info": company_data,
#             "footer_info": footer_dict,
#             "title": "COVERAGE REPORT",
#             "meta_data": {
#                 "total": total,
#                 "total_page": total_page,
#                 "current_page": page,
#                 "size": size
#             }
#         }
#     )

# @app.get("/api/v1/wb/coverage-report/download_excel/", tags=['Reports'])
# async def download_coverage_report(
#     province_id: str = "",
#     district_id: str = "",
#     commune_id: str = "",
#     hide_zero_outlet: bool = False,
#     page: int = 1,
#     size: int = 10000,
#     lang: str = "",
#     current_user: User = Depends(get_current_active_user),
# ):
#     lang = lang if lang else current_user.language

#     # Get Main data
#     list_dict = get_coverage_data(
#         current_user,
#         province_id,
#         district_id,
#         commune_id,
#         hide_zero_outlet,
#         page,
#         size,
#         lang
#     )
#     df = list_dict['data_df']

#     # Extract report header
#     report_header_list = [
#         'Province code',
#         'Province',
#         'Province (Khmer)',
#         'Province (English)',
#         'District code',
#         'District',
#         'District (Khmer)',
#         'District (English)',
#         'Commune code',
#         'Commune',
#         'Commune (Khmer)',
#         'Commune (English)',
#         'Mapp DISTnCOM',
#         'Outlet Coverage'
#     ]
#     # Alternative method
#     column_mapping = {}
#     for orig_col, formatted_col in zip(df.columns, report_header_list):
#         column_mapping[orig_col] = formatted_col

#     title_report = "Coverage Report"
#     excel_gen = ExcelGenerator("coverage_report.xlsx")

#     # Add multiple sheets
#     excel_gen.add_sheet(title_report)

#     # Set title for the sheet
#     excel_gen.set_title(title_report, merge_range="A1:N1", sheet_name=title_report)

#     # Add headers
#     excel_gen.set_header(report_header_list, sheet_name=title_report)
#     excel_gen.add_dynamic_rows(jsonable_encoder(df.to_dict(orient="records")), column_mapping, sheet_name=title_report)

#     # Get Excel file for API response (in-memory)
#     excel_file = excel_gen.get_excel_file()

#     # Return the Excel file as a streaming response
#     return StreamingResponse(
#         excel_file,
#         media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
#         headers={"Content-Disposition": "attachment; filename=coverage_report.xlsx"}
#     )

# def get_coverage_data(
#     current_user: object,
#     province_id: str = "",
#     district_id: str = "",
#     commune_id: str = "",
#     hide_zero_outlet: bool = False,
#     page: int = 1,
#     size: int = 10,
#     lang: str = ''
# ):
#     filters = []

#     # Aliases for joining tables
#     PROV = aliased(TBL_PROVINCE)
#     DIST = aliased(TBL_DISTRICT)
#     COMM = aliased(TBL_COMMUNE)
#     OLET = aliased(TBL_CUSTOMER_RECEIVING_ADDRESS)
#     CDES = aliased(TBL_CUSTOMER_DEPOT_SETTING)

#     # Filter by province
#     if province_id:
#         list_province = province_id.split(',')
#         filters.append(OLET.province_id.in_(list_province))

#     # Filter by district
#     if district_id:
#         list_district = district_id.split(',')
#         filters.append(OLET.district_id.in_(list_district))

#     # Filter by commune
#     if commune_id:
#         list_commune = commune_id.split(',')
#         filters.append(OLET.commune_id.in_(list_commune))

#     if hide_zero_outlet:
#         filters.append(OLET.commune_id != '')

#     # Subquery to get customer_ids to exclude
#     exclude_outlet_subquery = db.query(CDES.customer_id).subquery()
#     exclude_outlet = db.query(exclude_outlet_subquery.c.customer_id).scalar_subquery()

#     # Query the data (select raw columns only)
#     data_obj = db.query(
#         PROV.id.label('province_code'),
#         PROV.name.label('province_name_en'),
#         PROV.name_lc.label('province_name_lc'),
#         DIST.id.label('district_code'),
#         DIST.name.label('district_name_en'),
#         DIST.name_lc.label('district_name_lc'),
#         COMM.id.label('commune_code'),
#         COMM.name.label('commune_name_en'),
#         COMM.name_lc.label('commune_name_lc'),
#         func.count(OLET.id).label('outlet_coverage')
#     ).select_from(COMM) \
#     .outerjoin(
#             OLET,
#             and_(
#                 OLET.commune_id == COMM.id,
#                 OLET.parent_id.notin_(exclude_outlet)
#             )
#         ) \
#     .join(DIST, DIST.id == COMM.district_id) \
#     .join(PROV, PROV.id == DIST.province_id) \
#     .filter(*filters) \
#     .group_by(
#         PROV.id, PROV.name, PROV.name_lc,
#         DIST.id, DIST.name, DIST.name_lc,
#         COMM.id, COMM.name, COMM.name_lc
#         ) \
#     .order_by(PROV.id.cast(Integer).asc())

#     num_data = data_obj.count()
#     data_obj = data_obj.limit(size).offset((page - 1) * size)
#     my_df = pd.read_sql(data_obj.statement, engine)

#     # Perform formatting at the DataFrame level
#     mask = my_df['province_code'] == '12' # Main condition for Capital (PP)
#     # Province columns
#     my_df['province_kh'] = 'ខេត្ត' + my_df['province_name_lc']
#     my_df.loc[mask, 'province_kh'] = 'រាជធានី' + my_df.loc[mask, 'province_name_lc']

#     my_df['province_en'] = my_df['province_name_en'] + ' Province'
#     my_df.loc[mask, 'province_en'] = my_df.loc[mask, 'province_name_en'] + ' Capital'
#     my_df['province'] = my_df['province_code'].apply(lambda x: str(x).zfill(2)) + '_' + my_df['province_kh']

#     # District columns
#     my_df['district_kh'] = 'ស្រុក' + my_df['district_name_lc']
#     my_df.loc[mask, 'district_kh'] = 'ខណ្ឌ' + my_df.loc[mask, 'district_name_lc']

#     my_df['district_en'] = my_df['district_name_en'] + ' District'
#     my_df.loc[mask, 'district_en'] = my_df.loc[mask, 'district_name_en'] + ' Khan'
#     my_df['district'] = my_df['province_code'].apply(lambda x: str(x).zfill(2)) + '_' + my_df['district_kh']

#     # Commune columns
#     my_df['commune_kh'] = 'ឃុំ' + my_df['commune_name_lc']
#     my_df.loc[mask, 'commune_kh'] = 'សង្កាត់' + my_df.loc[mask, 'commune_name_lc']

#     my_df['commune_en'] = my_df['commune_name_en'] + ' Commune'
#     my_df.loc[mask, 'commune_en'] = my_df.loc[mask, 'commune_name_en'] + ' Sangkat'
#     my_df['commune'] = my_df['province_code'].apply(lambda x: str(x).zfill(2)) + '_' + my_df['commune_kh']

#     # Map district and commune
#     my_df['map_dist_n_com'] = my_df['district_code'].astype(str) + '_' + my_df['commune_code'].astype(str)

#     # Drop the raw columns if you don't need them in the final output
#     my_df = my_df.drop(columns=[
#         'province_name_en', 'province_name_lc',
#         'district_name_en', 'district_name_lc',
#         'commune_name_en', 'commune_name_lc'
#     ])

#     desired_column_order = [
#         'province_code',
#         'province',
#         'province_kh',
#         'province_en',
#         'district_code',
#         'district',
#         'district_kh',
#         'district_en',
#         'commune_code',
#         'commune',
#         'commune_kh',
#         'commune_en',
#         'map_dist_n_com',
#         'outlet_coverage'
#     ]
#     my_df = my_df.reindex(columns=desired_column_order)
#     my_df['province_code'] = my_df['province_code'].astype(int)
#     my_df = my_df.sort_values(by='province_code', ascending=True)

#     # Fill NaN values with empty strings
#     my_df = my_df.fillna('')

#     result_dict = {
#         'data_df': my_df,
#         'num_data': num_data
#     }

#     return result_dict