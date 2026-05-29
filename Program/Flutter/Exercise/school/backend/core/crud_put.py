
import threading
from fastapi.encoders import jsonable_encoder
from fastapi import HTTPException
from fastapi.responses import JSONResponse
from api.system_date.models import TBL_SYSTEM_DATE
from api.user.models import TBL_RECORD_LOCK, TBL_USER, TBL_USER_ROLE
from config import BASE_DIR
from .db import db
from sqlalchemy import or_, func
import core.lib as core_lib
from datetime import datetime
import time, uuid, os, ast, re
from api.module.models import TBL_MODULE
from lib.render_api import render_detail, response_msg
from core.logger import logger
from main import app
___ = core_lib.getLang

class CRUD_PUT:
  
  def before_update(self):
    return True, ''

  def after_update(self):
    return True, ''
  
  def put(self, id, item, sub_item=None, current_user={}, bg_tasks=None, schema=None, re_type='', lang='en'):
    try:
      self.id           = id
      self.lang         = lang
      self.item         = item
      self.record_type  = re_type
      self.sub_item     = sub_item
      self.current_user = current_user
      self.item.update({'id': id})
      self.item.pop('re_version', None)
      self.item.pop('system_date', None)
      self.item.pop('re_created_by', None)
      self.item.pop('re_created_at', None)
      self.item.pop('re_updated_by', None)
      self.item.pop('re_updated_at', None)
      
      auth_data = []
      
      # Get form data
      data = dict(self.item)
      data.update(dict(is_manual_validation=True, id=id, lang=lang, current_user=jsonable_encoder(current_user)))
      # Re-validation with language
      # schema(**data)

      Dict = {
        're_updated_by': current_user.id,
        're_updated_at': datetime.now(),
        'authorization': auth_data
      }
      
      clr = self.check_locked_record()
      if not clr[0]: return clr[1]
      
      bs = self.before_update()
      if not bs[0]:
        return JSONResponse({
          'ok'        : False,
          'status'    : 400,
          'title'     : ___('notice', {}, lang),
          "message"   : ___('try_again_in_title', {}, lang),
          "error"     : bs[1],
          "request_id": app.state.request_id
        } , status_code = 400)
      
      wfs = self.execute_workflow_status()
      if not wfs[0]:
        return JSONResponse({
          'ok'        : False,
          'status'    : 400,
          'title'     : ___('notice', {}, lang),
          "message"   : ___('try_again_in_title', {}, lang),
          "error"     : wfs[1],
          "request_id": app.state.request_id
        } , status_code = 400)

      
      if re_type == 'UNAUTH':
        main_model = getattr(self.moduleList, str(self.model.__name__) + '_UNAUTH')
        unObj = self.db.query(main_model).\
          filter(main_model.id == id, main_model.company_id == current_user.token_working_company_id).first()
        Dict.update({
          're_status'  : unObj.re_status,
          'system_date': unObj.system_date,
          'branch_id'  : unObj.branch_id,
          'company_id' : unObj.company_id
        })

        updated_field_data = self.find_updated_fields_with_value(jsonable_encoder(unObj), self.item)
        updated_field_data.update({'id': id})
        core_lib.set_user_activity_log(self.db, current_user, self.module, 'U', updated_field_data, direct_commit=False)
          
        obj = self.delete_unauth(id, current_user)
        if not obj[0]:
          raise HTTPException(status_code=404, detail=obj[1])

        self.item.update(Dict)
        obj = main_model(**self.item)
        self.db.add(obj)

        if sub_item:
          for sub_item_key, list_sub_item in sub_item.items():
            sub_model = self.sub_models[sub_item_key]
            sub_model = getattr(self.moduleList, str(sub_model.__name__) + '_UNAUTH')
            id_count = 0

            if list_sub_item:
              list_sub_item = sorted(list_sub_item, key=lambda x: (x.get("id") is None, int(x.get("id", '0_0').split('_')[0]) if x.get("id") else 0))
              s_uuid = str(self.id).replace('-', '')
                
              for st in list_sub_item:
                st.update(Dict)
                st.update({'parent_id': id})
                  
                if 'id' in st and st['id'] not in ['', None]:
                  id_count = int(st['id'].split('_')[0])
                  
                else:
                  id_count += 1
                  st.update({'id': '%s_%s' % (id_count, s_uuid)})

                s_obj = sub_model(**st)
                self.db.add(s_obj)

        bs = self.after_update()
        if not bs[0]:
          return JSONResponse({
            'ok'        : False,
            'status'    : 400,
            'title'     : ___('notice', {}, lang),
            "message"   : ___('try_again_in_title', {}, lang),
            "error"     : bs[1],
            "request_id": app.state.request_id
          } , status_code = 400)
        
        self.remove_locked_record()
        self.db.commit()
        obj = self.view_item(id, '' if re_type == 'AUTH' else '_%s' % re_type, current_user=current_user, message='record_updated_as_unau')
        return obj


      message = 'record_updated'
      obj = self.db.query(self.model).filter(self.model.id == id, self.model.company_id == current_user.token_working_company_id)      
      obj_data = obj.first()
      if obj_data:
        if (self.current_user.token_working_branch_id != obj_data.branch_id or 
            (self.current_user.token_working_branch_id == obj_data.branch_id and self.current_user.token_working_company_id != obj_data.company_id)):
          raise HTTPException(status_code=404, detail=core_lib.getLang("cannot_update_record_cross_branch", lang=current_user.language))
        
        Dict.update({
          'system_date': obj_data.system_date,
          'branch_id'  : obj_data.branch_id,
          'company_id' : obj_data.company_id
        })
        ntf_msg = ''
        hm = getattr(self.moduleList, str(self.model.__name__) + '_HISTORY')
        
        updated_field_data = self.find_updated_fields_with_value(jsonable_encoder(obj.first()), self.item)
        updated_field_data.update({'id': id})
        core_lib.set_user_activity_log(self.db, current_user, self.module, 'U', updated_field_data, direct_commit=False)
        
        if self.get_num_of_auth():
          print('Num of auth: ', self.get_num_of_auth())
          ''' case update authorization record 
          - remove previous unauthorized record and
          - create new unauthorized record
          '''
          ntf_msg = ' as unauthorized record'
          re_type = '_UNAUTH'
          message = 'record_updated_as_unau'
          self.delete_unauth(id, current_user)
          main_model = getattr(self.moduleList, str(self.model.__name__) + '_UNAUTH')
          # Dict.update({'re_status': 'EDIT', 're_version': int(obj.first().re_version) + 1})
          h_obj = self.db.query(hm.re_version).filter(
            hm.id == id,hm.company_id == current_user.token_working_company_id
          ).order_by(hm.re_version.desc()).first()
          # r_v = int(h_obj.re_version + 1 if h_obj else obj.first().re_version) + 1
          r_v = int(obj.first().re_version) + 1
          if h_obj and r_v < int(h_obj.re_version):
            r_v = int(h_obj.re_version) + 1
            
          Dict.update({'re_status': 'EDIT', 're_version': r_v})
          self.item.update(Dict)

          obj = main_model(**self.item)
          self.db.add(obj)

          if sub_item:
            for sub_item_key, list_sub_item in sub_item.items():
              sub_model = self.sub_models[sub_item_key]
              sub_model = getattr(self.moduleList, str(sub_model.__name__) + '_UNAUTH')
              id_count  = 0

              if list_sub_item:
                list_sub_item = sorted(list_sub_item, key=lambda x: (x.get("id") is None, int(x.get("id", '0_0').split('_')[0]) if x.get("id") else 9999))
                s_uuid = str(self.id).replace('-', '')
      
                for st in list_sub_item:
                  st.update(Dict)
                  st.update({'parent_id': id})
                  
                  if 'id' in st and st['id'] not in ['', None]:
                    id_count = int(st['id'].split('_')[0])
                    
                  else:
                    id_count += 1
                    st.update({'id': '%s_%s' % (id_count, s_uuid)})

                  s_obj = sub_model(**st)
                  self.db.add(s_obj)

        else:
          ''' 
          case edit record without authorization 
          - copy live record to history
          - update live record for main record
          - remove sub live record and create new 
          '''
          self.copy_data_from('', '_HISTORY', id)
          h_obj = self.db.query(hm.re_version).\
            filter(hm.id == id,hm.company_id == current_user.token_working_company_id).\
            order_by(hm.re_version.desc()).first()
          
          r_v = int(obj.first().re_version) + 1
          if h_obj and r_v < int(h_obj.re_version):
            r_v = int(h_obj.re_version) + 1

          Dict.update({'re_version': r_v})
          
          auth_data.append({
            'id': current_user.id,
            'status': 'APPROVED',
            'datetime': str(datetime.now())
          })
          Dict.update({'authorization': auth_data})
          # Dict.update({'re_version': int(obj.first().re_version) + 1})
          self.item.update(Dict)
          obj.update(self.item)

          if sub_item:
            for sub_item_key, list_sub_item in sub_item.items():
              sub_model = self.sub_models[sub_item_key]
              self.db.query(sub_model).filter(
                sub_model.parent_id == id, 
                sub_model.company_id == current_user.token_working_company_id
              ).delete()
              id_count = 0

              if list_sub_item:
                list_sub_item = sorted(list_sub_item, key=lambda x: (x.get("id") is None, int(x.get("id", '0_0').split('_')[0]) if x.get("id") else 9999))
                s_uuid = str(self.id).replace('-', '')
                for st in list_sub_item:
                  st.update(Dict)
                  st.update({'parent_id': id, 'company_id':current_user.token_working_company_id})
                  
                  if 'id' in st and st['id'] not in ['', None]:
                    id_count = int(st['id'].split('_')[0])
                    
                  else:
                    id_count += 1
                    st.update({'id': '%s_%s' % (id_count, s_uuid)})

                  s_obj = sub_model(**st)
                  self.db.add(s_obj)
        
        bs = self.after_update()
        if not bs[0]:
          return JSONResponse({
            'ok'        : False,
            'status'    : 400,
            'title'     : ___('notice', {}, lang),
            "message"   : ___('try_again_in_title', {}, lang),
            "error"     : bs[1],
            "request_id": app.state.request_id
          } , status_code = 400)

        # Check if the module is sync enabled
        self.load_sync_conditions()
        self.sync_record_to_central(self.id)

        self.remove_locked_record()
        self.db.commit()
        obj = self.view_item(id, '' if re_type == 'AUTH' else '%s' % re_type, current_user=current_user, message=message)
        
        def get_type():
          return re.sub(r'_', '', re_type if re_type else 'AUTH')
      
        default_message = {
          'type'       : get_type(),
          'action'     : "UPDATE",
          'module'     : f"{self.module}",
          'record_id'  : f"{id}",
          'image'      : "",
          'title'      : '%s Updating' % (self.module),
          'description': '%s with ID %s was updated%s by %s %s' % (self.module, id, ntf_msg, self.current_user.first_name, self.current_user.last_name),
        }
        threading.Thread(target=core_lib.push_notification,kwargs={'module': self.module, 'message': default_message}).start()
        
        return obj

      else:
        raise HTTPException(status_code=404, detail=core_lib.getLang("record_not_found", lang=current_user.language))

    except ValueError as e:
      print('ValueError', str(e))
      # Regex pattern to match dictionaries including nested ones
      pattern = r'\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}'
      # Find all matches in the string
      matches = re.findall(pattern, str(e))
      if matches:
          try:
              parsed_error = ast.literal_eval(matches[0])
          except Exception:
              parsed_error = {"error": str(e)}
      else:
          parsed_error = {"error": str(e)}

      return_data = dict(
        status=False,
        title=___('notice', {}, lang),
        module='data',
        message=___('try_again_in_title', {}, lang),
        # error=ast.literal_eval(matches[0])
        error=parsed_error
      )
      return render_detail(**return_data)
    
    except Exception as e:
      self.db.rollback()
      logger.error(e)
      raise e
      # if os.getenv('ENVIROMENT') == 'dev':
      #   return response_msg(status=False, title=___('notice', {}, lang), msg=str(e), code=500, error={}, data={})
      # else:
      #   raise e
      
    finally:
      self.db.close()

  def check_locked_record(self):
    locked_obj = self.db.query(TBL_RECORD_LOCK).\
      filter(
        TBL_RECORD_LOCK.module_name == self.module,
        TBL_RECORD_LOCK.module_id   == self.id,
        TBL_RECORD_LOCK.locked_by   != self.current_user.id,
        TBL_RECORD_LOCK.record_type == (self.record_type if self.record_type else 'AUTH'),
        TBL_RECORD_LOCK.company_id  == self.current_user.token_working_company_id
      ).first()
      
    if locked_obj:
      locked_by = self.db.query(TBL_USER).filter(TBL_USER.id == locked_obj.locked_by).first()
      return False, JSONResponse({
        'ok'        : False,
        'status'    : 400,
        'title'     : ___('notice', {}, self.lang),
        "message"   : ___('record_locked_by', {'name': f'{locked_by.last_name} {locked_by.first_name}'}, self.lang),
        "error"     : {},
        "request_id": app.state.request_id
      } , status_code = 400)
    
    else:
      self.db.query(TBL_RECORD_LOCK).filter(TBL_RECORD_LOCK.module_name == self.module, TBL_RECORD_LOCK.module_id == self.id).delete()
    
    return True, ''
      
  def remove_locked_record(self):
    self.db.query(TBL_RECORD_LOCK).filter(
      TBL_RECORD_LOCK.module_name == self.module,
      TBL_RECORD_LOCK.module_id   == self.id,
      TBL_RECORD_LOCK.locked_by   == self.current_user.id,
      TBL_RECORD_LOCK.record_type == (self.record_type if self.record_type else 'AUTH'),
      TBL_RECORD_LOCK.company_id  == self.current_user.token_working_company_id
    ).delete()

  def find_updated_fields_with_value(self, old_data, new_data):
    updated_fields = {}
    for key in new_data:
      if key in old_data:
        if old_data[key] != new_data[key]:
          updated_fields[key] = {
            'old_value': old_data[key],
            'new_value': new_data[key]
          }

    print('Updated Fields:', updated_fields)
    return updated_fields