
from fastapi.encoders import jsonable_encoder
from api.branch.models import TBL_BRANCH
from api.module.models import TBL_MODULE
from api.user.models import TBL_RECORD_LOCK, TBL_USER
from config import root_path, BASE_DIR, image_path
from .db import db
import core.lib as core_lib
from datetime import datetime
from sqlalchemy import or_, func
from sqlalchemy.dialects.postgresql import JSON
import time, uuid, os
from lib.render_api import render_detail, response_msg
from core.logger import logger
from main import app
___ = core_lib.getLang
from sqlalchemy.orm import aliased

class CRUD_VIEW:
  
  def get_vsi_query(self, record_type=''): 
    query = {}
    for k, v in self.sub_models.items():
      query.update({k: self.db.query(getattr(self.moduleList, str(v.__name__) + record_type))})
      
    return query
  
  def get_vsi_live_obj(self)    : return self.get_vsi_query()
  def get_vsi_unauth_obj(self)  : return self.get_vsi_query('_UNAUTH')
  def get_vsi_history_obj(self) : return self.get_vsi_query('_HISTORY')
  def get_vsi_deleted_obj(self) : return self.get_vsi_query('_DELETED')
  def get_vsi_rejected_obj(self): return self.get_vsi_query('_REJECTED')

  def after_viewed(self): pass
  def before_view_response(self, item): return item
  
  def view_item(self, id, re_type, version='', re_time='', current_user=None, is_view_edit=False, lang: str = 'en', message=''):
    try:
      self.id     = id
      self.current_user = current_user
      self.header = self.get_header()
      self.footer = self.get_footer()
      model       = getattr(self.moduleList, str(self.model.__name__) + re_type) if re_type else self.model
      obj         = {
        ''         : self.get_list_live_obj,
        '_HISTORY' : self.get_list_history_obj,
        '_UNAUTH'  : self.get_list_unauth_obj,
        '_DELETED' : self.get_list_deleted_obj,
        '_REJECTED': self.get_list_rejected_obj
      }.get(re_type, self.get_list_live_obj)()
      
      if not obj:
        obj = self.db.query(model)
          
      obj = obj.filter(model.id == id, model.company_id==self.current_user.token_working_company_id)
      
      fields = []
      self.header.append({'field': 're_created_by'})
      self.header.append({'field': 're_updated_by'})
      self.header.append({'field': 're_created_at'})
      self.header.append({'field': 're_updated_at'})
      self.header.append({'field': 're_status'})
      self.header.append({'field': 're_version'})
      self.header.append({'field': 'branch_id'})
      self.header.append({'field': 'authorization'})
      self.header.append({'field': 'flow_status'})
      self.module_obj = self.db.query(TBL_MODULE).filter(TBL_MODULE.name == self.module).first()
      
      fields = core_lib.get_list_select_field(model, self.header,self.module_obj,self.mps)
       
      obj = obj.with_entities(*fields)
      
      if re_type in ['_HISTORY', '_DELETED', '_REJECTED']:
        if version:
          obj = obj.filter(model.re_version == version)

        if re_time and re_type == '_DELETED':
          obj = obj.filter(model.re_deleted_at == re_time)

      if core_lib.check_role_view_all(self.db, current_user, self.module):
        obj = obj.first()
      else:
        obj = obj.filter(or_(
          model.re_created_by == current_user.id,
          model.re_updated_by == current_user.id
        )).first()

      if not obj:
        return response_msg('View records', 'record not found', 404, False, error={}, data={})
        
      item = {'item': self.get_authorization(jsonable_encoder(obj))}
      sub_item = {}

      for k, sm in self.sub_models.items():
        
        sub_model = sm if re_type == '' else getattr(self.moduleList, str(sm.__name__) + re_type)
        s_obj = {
          ''         : self.get_vsi_live_obj,
          '_HISTORY' : self.get_vsi_history_obj,
          '_UNAUTH'  : self.get_vsi_unauth_obj,
          '_DELETED' : self.get_vsi_deleted_obj,
          '_REJECTED': self.get_vsi_rejected_obj
        }.get(re_type, self.get_vsi_live_obj)()
        
        if not getattr(self, 'get_header_sub', None):
          s_obj  = self.db.query(sub_model)
          fields = [getattr(sub_model, col) for col in sub_model.__table__.columns.keys() if col not in self.exclude_fields]
          
        else:
          s_obj    = s_obj.get(k)
          s_fields = self.get_header_sub().get(k, [])
          fields   = core_lib.get_list_select_field(sub_model, s_fields, self.module_obj, self.mps)
          
        s_obj = s_obj.with_entities(*fields).filter(sub_model.parent_id == id)
          
        if version:
          s_obj = s_obj.filter(sub_model.re_version == version)

        s_obj = s_obj.all()
        sub_item.update({k: jsonable_encoder(s_obj)})

      if sub_item:
        item.update({'sub_items': sub_item})

      data = self.before_view_response(jsonable_encoder(item))
      self.after_viewed()
      
      if is_view_edit:
        lr = self.lock_record(record_type=re_type)
        if not lr[0]: message = lr[1]
      
      return {
        'ok'        : True,
        'status'    : 200,
        'title'     : self.module,
        "message"   : message if message else core_lib.getLang('data_retrieved_successful', lang=lang),
        "error"     : {},
        'data'      : data,
        "request_id": app.state.request_id
      }

    except Exception as e:
      self.db.rollback()
      logger.error(e)
      raise e
    finally:
      self.db.close()

  def lock_record(self, record_type=''):
    if record_type == '':
      record_type = 'AUTH'
    
    elif record_type == '_UNAUTH':
      record_type = 'UNAUTH'
      
    else:
      return True, 'Record would not be locked'
    
    lock = self.db.query(TBL_RECORD_LOCK).\
      filter(
        TBL_RECORD_LOCK.module_name == self.module,
        TBL_RECORD_LOCK.module_id   == self.id,
        TBL_RECORD_LOCK.record_type == record_type,
        TBL_RECORD_LOCK.locked_by   != self.current_user.id,
        TBL_RECORD_LOCK.company_id  == self.current_user.token_working_company_id
      ).first()
      
    if lock:
      u_obj = self.db.query(TBL_USER).filter(TBL_USER.id == lock.locked_by).first()
      return False, f'Record already locked by {u_obj.first_name} {u_obj.last_name} at {lock.locked_at}'
    
    else:
      locked_record_obj = self.db.query(TBL_RECORD_LOCK).\
        filter(
          TBL_RECORD_LOCK.module_name == self.module,
          TBL_RECORD_LOCK.module_id   == self.id,
          TBL_RECORD_LOCK.record_type == record_type,
          TBL_RECORD_LOCK.company_id  == self.current_user.token_working_company_id
        ).first()
      
      if locked_record_obj:
        locked_record_obj.locked_by = self.current_user.id
        locked_record_obj.locked_at = datetime.now()
        
      else:
        locked_record_obj = TBL_RECORD_LOCK(
          module_name = self.module,
          module_id   = self.id,
          record_type = record_type,
          locked_by   = self.current_user.id,
          locked_at   = datetime.now(),
          company_id  = self.current_user.token_working_company_id
        )
      
      self.db.add(locked_record_obj)
      self.db.commit()
      return True, 'Record locked successfully'
 
      
  def get_authorization(self, item):
    if item:
      auth = item.get('authorization',[])
      if auth:
        auth_data = []
        for a in auth:
          if a.get('id') != 'SYSTEM':
            user_obj = self.db.query(TBL_USER).filter(TBL_USER.id == a.get('id')).first()
            a.update({'name': f'{user_obj.first_name} {user_obj.last_name}' if user_obj else ''})
          else:
            a.update({'name': 'SYSTEM'})

          auth_data.append(a)
            
        item.update({'authorization': auth_data})
      
      if item.get('re_created_by') == 'SYSTEM':
        item.update({'re_created_by_name': 'SYSTEM'})

      else:
        uc_obj = self.db.query(TBL_USER).filter(TBL_USER.id == item.get('re_created_by')).first()
        item.update({'re_created_by_name': f'{uc_obj.first_name} {uc_obj.last_name}' if uc_obj else ''})
      
      uu_obj = self.db.query(TBL_USER).filter(TBL_USER.id == item.get('re_updated_by')).first()
      item.update({'re_updated_by_name': f'{uu_obj.first_name} {uu_obj.last_name}' if uu_obj else ''})
      branch_obj = self.db.query(TBL_BRANCH).filter(TBL_BRANCH.id == item.get('branch_id')).first()
      item.update({'branch_name': branch_obj.name if branch_obj else ''})
      
    return item