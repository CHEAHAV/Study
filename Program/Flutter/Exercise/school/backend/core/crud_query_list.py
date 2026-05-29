import json
from fastapi.encoders import jsonable_encoder

from api.module.models import TBL_FORM_MODULE, TBL_MODULE
from .db import db
import core.lib as core_lib
from sqlalchemy import or_, func, and_
from sqlalchemy.dialects.postgresql import JSON
import math
from core.logger import logger
from main import app
___ = core_lib.getLang

class CRUD_QUERY_LIST:
  query_list_fields = []    
  def before_query_list(self): pass
  def update_query_list_filters(self, filters): return filters
  
  def query_list(self, page=1, size=2, current_user={}, record_type='AUTH', column=[], lang: str = 'en', filters=None, sort=None, search=None, sub_item=None):
    try:
      
      self.header = self.get_header()
      self.footer = self.get_footer()
      self.current_user = current_user
      filters = self.update_query_list_filters(self, filters)
      self.before_query_list()
      sub_item, parent_id  = (sub_item.split(',') + ['', ''])[:2]
      obj, model, header = self.get_obj_and_model(self.model, sub_item, record_type)
      
      if not obj:
        obj = self.db.query(model)
        
      obj = obj.filter(or_(model.company_id == current_user.token_working_company_id, and_(model.company_id == 'SYSTEM', model.re_is_public == True)))
      if parent_id:
        obj = obj.filter(model.parent_id == parent_id)

      if search:
        arr = core_lib.get_list_search(model, search, header)
        if arr:
          obj = obj.filter(or_(*arr))
      
      if filters:
        filters = json.loads(filters)
        arr = core_lib.get_list_filter(model, filters, header)
        if arr:
          obj = obj.filter(*arr)
      
      if self.filters:
        arr = core_lib.get_list_filter(model, self.filters, header)
        if arr:
          obj = obj.filter(*arr)
          
      if sort:
        arr = core_lib.get_list_sort(model, sort, header)
        if arr:
          obj = obj.order_by(*arr)
      else:
        obj = obj.order_by(model.re_created_at.desc(),model.id)
  
      column = column.split(',') if column else []
      
      page = page - 1
      # if self.module not in self.get_exclude_branch_filter_module():
      #   obj = obj.filter(model.branch_id == current_user.working_branch)
      list_by_access_branches, list_all = False, False
      module_obj  = db.query(TBL_FORM_MODULE).\
                    join(TBL_MODULE, TBL_FORM_MODULE.module_id==TBL_MODULE.id).\
                    filter(TBL_FORM_MODULE.company_id==current_user.token_working_company_id).\
                    filter(TBL_MODULE.name==self.module).\
                    first()
      if module_obj:
        # list all branches(LABS), list by access branches(LBABS)
        if module_obj.query_list == 'LBABS':
          list_by_access_branches = True
        elif module_obj.query_list == 'LABS':
          list_all = True
        
      if list_by_access_branches:
        obj = obj.filter(model.branch_id.in_( current_user.access_branches.split(',') ))
      elif not list_all:
        obj = obj.filter(model.branch_id == current_user.token_working_branch_id)
        
      data = obj.limit(size).offset(page * size)

      #if core_lib.check_role_view_all(current_user, self.module):
      #  data = obj.limit(size).offset(page * size)

      #else:
      #  data = obj.filter(or_(
      #    model.re_created_by == current_user.id,
      #    model.re_updated_by == current_user.id
      #  )).limit(size).offset(page * size)

      self.module_obj = self.db.query(TBL_MODULE).filter(TBL_MODULE.name == self.module).first()
      column_header = []
      fields = []
      
      if column:
        if self.query_list_fields:
          c = list(set(column) & set(self.query_list_fields))
          column = c if c else column

        for f in header:
          if f.get('field') in column or f.get('label') in column:
            column_header.append(f)
      
      elif self.query_list_fields:
        for f in header:
          if f.get('field') in self.query_list_fields or f.get('label') in self.query_list_fields:
            column_header.append(f)

      else:
        column_header = header
            
      fields = core_lib.get_list_select_field(model, column_header,self.module_obj,self.mps)
      data = data.with_entities(*fields)

      data = data.all()
      res_data = self.before_response(jsonable_encoder(data))
      
      total = obj.count()
      t_page = math.ceil(total / size)

      result = {
        "ok"     : True,
        "status" : 200,
        "title"  : self.module,
        "message": core_lib.getLang("data_retrieved_successful", lang=lang),
        "error"  : {},
        "data"   : {
          "lists"    : res_data,
          "meta_data": {
            "total"       : total,
            "total_page"  : t_page,
            "current_page": page,
            "size"        : size
          },
        },
        "request_id": app.state.request_id
      }
      self.after_listed()
      return result

    except Exception as e:
      self.db.rollback()
      logger.error(e)
      raise e

    finally:
      self.db.close()
      