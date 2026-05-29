import json
from fastapi.encoders import jsonable_encoder
from config import root_path, BASE_DIR, image_path
from .db import db
import core.lib as core_lib
from datetime import datetime
from sqlalchemy import cast, String, or_, func, and_, select, union_all, literal
from sqlalchemy.dialects.postgresql import JSON
import time, uuid, os, math
from api.module.models import TBL_FORM_MODULE, TBL_MODULE
from lib.render_api import render_detail
from core.logger import logger
from api.user.models import *
from itertools import chain
from sqlalchemy.orm import registry

mapper_registry = registry()
___ = core_lib.getLang


def build_select(model, source: str):
    cl = sorted([c.name for c in model.__table__.columns])
    return select(
        *[model.__table__.c[c] for c in cl],
        literal(source).label("re_source")
    )

def map_union_to_orm(class_name, union_sq, pk_cols):
  cls = type(class_name, (), {})  # 🔥 NEW CLASS
  mapper_registry.map_imperatively(cls, union_sq, primary_key=[union_sq.c[c] for c in pk_cols])
  return cls

class UnionORMCache:
  _cache = {}
  @classmethod
  def get(cls, class_name, union_sq, pk_cols):
    if class_name not in cls._cache: 
      cls._cache[class_name] = map_union_to_orm(class_name, union_sq, pk_cols)
    return cls._cache[class_name]
    
class CRUD_LIST:
  list_by_access_branches = False
  list_all = False

  def after_listed(self): pass
  def update_request_filters(self, filters): return filters
  def before_response(self, data, obj = None): return data
  def get_list_query(self, model): return self.db.query(model)
  def get_list_live_obj(self)    : return self.get_list_query(self.model)
  def get_list_unauth_obj(self)  : return self.get_list_query(getattr(self.moduleList, str(self.model.__name__) + '_UNAUTH'))
  def get_list_history_obj(self) : return self.get_list_query(getattr(self.moduleList, str(self.model.__name__) + '_HISTORY'))
  def get_list_deleted_obj(self) : return self.get_list_query(getattr(self.moduleList, str(self.model.__name__) + '_DELETED'))
  def get_list_rejected_obj(self): return self.get_list_query(getattr(self.moduleList, str(self.model.__name__) + '_REJECTED'))
  
  def list(self, page=1, size=2, current_user={}, record_type='AUTH', column=[], lang: str = 'en', filters=None, sort=None, search=None, sub_item=None):
    try:
      self.current_user = current_user
      filters = self.update_request_filters(filters)
      obj, data = self.get_list_data(page, size, current_user, record_type, column, lang, filters, sort, search, sub_item)
      response = self.before_response(jsonable_encoder(data), obj)
      if isinstance(response, tuple) and len(response) == 2:
          res_data, summary = response
      else:
          res_data, summary = response, []
          
      total  = obj.count()
      t_page = math.ceil(total / size)
      result = self.list_response(res_data, summary, total, t_page, page, size, lang)

      self.after_listed()
      return result

    except Exception as e:
      self.db.rollback()
      logger.error(e)
      raise e

    finally:
      self.db.close()
      
  def get_obj_and_model(self, model, sub_item, record_type):
    """Helper function to get the object and model based on sub_item and record_type."""
    if sub_item:
        model  = self.sub_models.get(sub_item)
        header = self.get_header_sub().get(sub_item)
        
        obj_method_map = {
          'AUTH'    : self.get_vsi_live_obj,
          'HISTORY' : self.get_vsi_history_obj,
          'UNAUTH'  : self.get_vsi_unauth_obj,
          'DELETED' : self.get_vsi_deleted_obj,
          'REJECTED': self.get_vsi_rejected_obj,
        }
        obj = obj_method_map.get(record_type, lambda: None)().get(sub_item)
        
    else:
        header = self.header
        # model  = self.model
        obj_method_map = {
          'AUTH'    : self.get_list_live_obj,
          'HISTORY' : self.get_list_history_obj,
          'UNAUTH'  : self.get_list_unauth_obj,
          'DELETED' : self.get_list_deleted_obj,
          'REJECTED': self.get_list_rejected_obj,
        }
        obj = obj_method_map.get(record_type, lambda: None)()
        
    model_suffix = {
      'HISTORY' : '_HISTORY',
      'UNAUTH'  : '_UNAUTH',
      'DELETED' : '_DELETED',
      'REJECTED': '_REJECTED',
    }.get(record_type)
    if model_suffix:
      model = getattr(self.moduleList, str(model.__name__) + model_suffix)
    
    return obj, model, header

  def get_count_record(self):
    c_l = self.db.query(self.model).count()
    c_u = self.db.query(getattr(self.moduleList, str(self.model.__name__) + '_UNAUTH')).count()
    c_h = self.db.query(getattr(self.moduleList, str(self.model.__name__) + '_HISTORY')).count()
    c_d = self.db.query(getattr(self.moduleList, str(self.model.__name__) + '_DELETED')).count()
    c_r = self.db.query(getattr(self.moduleList, str(self.model.__name__) + '_REJECTED')).count()

    return {
      "authorized"  : c_l,
      "unauthorized": c_u,
      "history"     : c_h,
      "deleted"     : c_d,
      "rejected"    : c_r
    }
    
  def get_list_data(self, page, size, current_user, record_type, column, lang, filters, sort, search, sub_item, ids=''):
    self.header = self.get_header()
    self.footer = self.get_footer()
    self.header.append({'field': 're_is_public', 'text': 'Is Public'})
    self.header.append({'field': 're_created_at', 'text': 'Created At'})
    self.header.append({'field': 're_status', 'text': 'Status'})
    self.header.append({'field': 're_version', 'text': 'Version'})
    self.header.append({'field': 'flow_status', 'text': 'Flow Status'})
    self.module_obj = self.db.query(TBL_MODULE).filter(TBL_MODULE.name == self.module).first()
    
    if record_type == 'ALL':  
      union_sq = union_all(
          build_select(self.model, "AUTH"),
          build_select(getattr(self.moduleList, str(self.model.__name__) + '_UNAUTH'), "UNAUTH"),
          build_select(getattr(self.moduleList, str(self.model.__name__) + '_REJECTED'), "REJECTED"),
      ).subquery()
      model = UnionORMCache.get(
          f"{self.module}UnionBaseModel",
          union_sq,
          pk_cols=["id", "company_id", "re_version", "re_deleted_at"]
      )
      record_type = 'AUTH'  # To reuse existing filtering logic
      self.header.append({'field': 're_source', 'text': 'Source'})

    else:
      model = self.model
      self.header.append({'case': [
        {'when': record_type == 'AUTH', 'then': 'AUTH'},
        {'when': record_type == 'UNAUTH', 'then': 'UNAUTH'},
        {'when': record_type == 'HISTORY', 'then': 'HISTORY'},
        {'when': record_type == 'DELETED', 'then': 'DELETED'},
        {'when': record_type == 'REJECTED', 'then': 'REJECTED'}
      ], 'text': 'Source', 'label': 're_source', 'else':'' })
      
    sub_item, parent_id  = (sub_item.split(',') + ['', ''])[:2]
    obj, model, header = self.get_obj_and_model(model, sub_item, record_type)
    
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
      obj = obj.order_by(model.re_updated_at.desc(),model.id)

    if ids:
      obj = obj.filter(model.id.in_(ids.split(',')))

    module_obj  = db.query(TBL_FORM_MODULE).\
                  join(TBL_MODULE, TBL_FORM_MODULE.module_id==TBL_MODULE.id).\
                  filter(TBL_FORM_MODULE.company_id==current_user.token_working_company_id).\
                  filter(TBL_MODULE.name==self.module).\
                  first()
    list_by_access_branches, list_all = False, False
    if module_obj:
      # list all branches(LABS), list by access branches(LBABS)
      if module_obj.list_view == 'LBABS':
        list_by_access_branches = True
      elif module_obj.list_view == 'LABS':
        list_all = True
      
    if list_by_access_branches:
      # Query returns a list of row objects
      ac_query = db.query(TBL_USER_LOCATION_ASSIGNMENT)\
          .filter(TBL_USER_LOCATION_ASSIGNMENT.user_id == current_user.id)\
          .filter(TBL_USER_LOCATION_ASSIGNMENT.accessible_company_id == current_user.token_working_company_id)\
          .all()

      # Flatten all accessible_branch_ids from each row
      # access_branches = list(chain.from_iterable(
      #     x.accessible_branch_ids.split(',') for x in ac_query
      # ))
      access_branches = ac_query.accessible_branch_ids.split(',')
      obj = obj.filter(or_(model.branch_id.in_(access_branches), and_(model.company_id == 'SYSTEM', model.re_is_public == True)))

    elif not list_all:
      obj = obj.filter(or_(model.branch_id == current_user.token_working_branch_id, and_(model.company_id == 'SYSTEM', model.re_is_public == True)))

    if not core_lib.check_role_view_all(self.db, current_user, self.module):
      obj = obj.filter(or_(
        model.re_created_by == current_user.id,
        model.re_updated_by == current_user.id
      ))
      
    data = obj.limit(int(size)).offset((int(page) - 1) * int(size))

    if header:
      column = column.split(',') if column else []
      if column:
        column_header = [f for f in header if f.get('field') in column or f.get('label') in column]
        fields = core_lib.get_list_select_field(model, column_header, self.module_obj, self.mps)
            
      else:
        fields = core_lib.get_list_select_field(model, header, self.module_obj, self.mps)
            
      data = data.with_entities(*fields)
      obj  = obj.with_entities(*fields)

    return obj, data.all()
