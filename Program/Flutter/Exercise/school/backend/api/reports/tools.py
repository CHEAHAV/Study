# from api.sale.logics import get_branch_obj, get_company_by_branch
# from fastapi.encoders import jsonable_encoder

# class ToolCore(object):
#     def get_company_data(branch:str = None) -> dict:
#         # get company
#         company_obj = get_company_by_branch(branch)
#         company_data = jsonable_encoder(company_obj) if company_obj else {}

#         # get branch
#         branch_obj = get_branch_obj(branch)
#         branch_data = jsonable_encoder(branch_obj) if branch_obj else {}

#         if branch == 'HO' or branch == 'HQ':
#           company_data = company_data
#           company_data['name'] = f"{company_data['name']}" if branch_data['name'] else company_data['name']
#         else:
#           company_data = branch_data

#         company_data['manager_name'] = branch_data.get('manager_name','')
#         company_data['branch_name'] = branch_data.get('name','')
#         company_data['branch_name_lc'] = branch_data.get('name_lc','')
#         return company_data