# from main import app
# from fastapi import Depends
# from core.security import User, Annotated, get_current_active_user
# from fastapi.encoders import jsonable_encoder
# from fastapi.responses import StreamingResponse
# from lib.excel_generator import ExcelGenerator

# @app.get('/api/v1/wb/daily-sale-report', tags=['Reports'])
# async def daily_sale_report(
#     current_user: Annotated[User, Depends(get_current_active_user)],
# ):
#      # Example headers and data
   
#     headers = {
#         'sales route': 'Sales Route',
#         'invoice number': 'Invoice Number',
#         'invoice date': 'Invoice Date',
#         'article code': 'Article Code',
#         'article description': 'Article Description',
#         'pack size': 'Pack Size',
#         'qty cases': 'Qty Cases',
#         'sales qty pc': 'Sales Qty PC',
#         'free quantity cases': 'Free Quantity Cases',
#         'free qty pc': 'Free Qty PC',
#         'salesman code': 'Salesman Code',
#         'salesman name': 'Salesman Name',
#         'outlet code': 'Outlet Code',
#         'invoice in a day': 'Invoice in a day',
#         'sku in a day': 'SKU in a day',
#         'unit price': 'Unit Price',
#         'sec gsv': 'Sec GSV',
#         'sec niv': 'Sec NIV',
#         'outlet name': 'Outlet Name',
#         'turnover in a day': 'Turnover in a day',
#         'invoice type': 'Invoice Type',
#         'total tax': 'Total Tax'
#     }

#     customers = [
#         {
#             'sales route': 'Route 1',
#             'invoice number': 'INV001',
#             'invoice date': '2023-10-01',
#             'article code': 'A001',
#             'article description': 'Product 1',
#             'pack size': '10',
#             'qty cases': 5,
#             'sales qty pc': 50,
#             'free quantity cases': 1,
#             'free qty pc': 10,
#             'salesman code': 'S001',
#             'salesman name': 'John Doe',
#             'outlet code': 'OUT001',
#             'invoice in a day': 1,
#             'sku in a day': 1,
#             'unit price': 100.0,
#             'sec gsv': 500.0,
#             'sec niv': 450.0,
#             'outlet name': 'Outlet 1',
#             'turnover in a day': 500.0,
#             'invoice type': 'Type 1',
#             'total tax': 50.0
#         },
#         {
#             'sales route': 'Route 2',
#             'invoice number': 'INV002',
#             'invoice date': '2023-10-02',
#             'article code': 'A002',
#             'article description': 'Product 2',
#             'pack size': '20',
#             'qty cases': 3,
#             'sales qty pc': 60,
#             'free quantity cases': 0,
#             'free qty pc': 0,
#             'salesman code': 'S002',
#             'salesman name': 'Jane Smith',
#             'outlet code': 'OUT002',
#             'invoice in a day': 1,
#             'sku in a day': 1,
#             'unit price': 200.0,
#             'sec gsv': 600.0,
#             'sec niv': 540.0,
#             'outlet name': 'Outlet 2',
#             'turnover in a day': 600.0,
#             'invoice type': 'Type 2',
#             'total tax': 60.0
#         }
#     ]
    
#     excel_name = "Daily Sale Report"
#     file_name = "daily_sale_report.xlsx"
#     excel_gen = ExcelGenerator(file_name)
    
#     # Add multiple sheets
#     excel_gen.add_sheet(excel_name)
#     excel_gen.add_dynamic_rows(jsonable_encoder(customers), headers, sheet_name=excel_name)

#     # Or Get Excel file for API response (in-memory)
#     excel_file = excel_gen.get_excel_file()
#     return StreamingResponse(
#         excel_file,
#         media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
#         headers={"Content-Disposition": f"attachment; filename={file_name}"}
#     )