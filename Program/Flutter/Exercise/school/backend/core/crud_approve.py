import threading
from fastapi.encoders import jsonable_encoder
from fastapi import Depends, APIRouter, HTTPException
from fastapi.responses import JSONResponse
from config import root_path, BASE_DIR, image_path
# from .db import db
import core.lib as core_lib
from datetime import datetime
import ast, re
import time, uuid, os
from api.module.models import TBL_MODULE
from lib.render_api import render_detail, render_fail_validation
from core.logger import logger
from main import app
___ = core_lib.getLang

class CRUD_APPROVE:
  
  def before_approve(self):
    return True, ''

  def after_approve(self):
    return True, ''
  
  def approve_multiple(self, id, comment=None, current_user={}, bg_tasks=None, lang: str = 'en'):
    try:
      ids = id.split(',')
      for i in ids:
        self.process_approve(i, comment, current_user, bg_tasks, lang=lang)

      return {'message': core_lib.getLang('record_authorized', lang=lang)}

    except Exception as e:
      self.db.rollback()
      logger.error(e)
      raise e
      # raise HTTPException(status_code=500, detail="Something went wrong")

    finally:
      self.db.close()

  def approve(self, id, comment=None, current_user={}, bg_tasks=None, lang: str = 'en'):
    try:
      return self.process_approve(id, comment, current_user, bg_tasks, lang=lang)
    except ValueError as e:
      print(str(e))
      # Regex pattern to match dictionaries including nested ones
      pattern = r'\{(?:[^{}]|\{(?:[^{}]|\{[^{}]*\})*\})*\}'
      # Find all matches in the string
      matches = re.findall(pattern, str(e))
      return_data = dict(
        status  = False,
        title   = ___('notice', {}, lang),
        module  = 'data',
        message = ___('try_again_in_title', {}, lang),
        error   = ast.literal_eval(matches[0])
      )
      return render_detail(**return_data)
    
    except Exception as e:
      self.db.rollback()
      logger.error(e)
      raise e
      # raise HTTPException(status_code=500, detail="Something went wrong")

    finally:
      self.db.close()
      
  def process_approve(self, id, comment=None, current_user={}, bg_tasks=None, lang: str = 'en'):
    self.current_user = current_user
    self.lang = lang
    modelDel = getattr(self.moduleList, str(self.model.__name__) + '_UNAUTH')
    obj = self.db.query(modelDel).filter(
      modelDel.id == id, 
      modelDel.company_id==current_user.token_working_company_id
    ).first()
    self.id = id
    self.cObj = obj

    if obj:
      if current_user.token_working_branch_id != obj.branch_id:
        return render_fail_validation(
          message = core_lib.getLang('error_auth_diff_branch', {}, lang=lang),
          errors  = {'message': core_lib.getLang('error_auth_diff_branch', {}, lang=lang)},
          lang    = lang
        )
        
      if current_user.id == obj.re_created_by:
        # return {'message': core_lib.getLang('error_self_auth', lang=lang)}
        if not core_lib.check_role_permission(self.db, current_user, self.module, 'SA'):
          return render_fail_validation(
            message = core_lib.getLang('error_self_auth', {}, lang=lang),
            errors  = {'message': core_lib.getLang('error_self_auth', {}, lang=lang)},
            lang    = lang
          )

      auth_data = list(obj.authorization) if obj.authorization else []
      noa = len(auth_data)
      is_auth = False

      for a in auth_data:
        if a['id'] == current_user.id:
          is_auth = True
          break

      if is_auth:
        # return {'message': core_lib.getLang('error_auth_more', lang=lang)}
        return render_fail_validation(
          message = core_lib.getLang('error_auth_more', {}, lang=lang),
          errors  = {'message': core_lib.getLang('error_auth_more', {}, lang=lang)},
          lang    = lang
        )
      noas, approve_status = core_lib.execute_workflow(self.db, self.module, current_user, obj)
      if noas == noa + 1 or noas == 0:

        if obj.re_status == 'DELETE':
          ntf_msg = ' deleting'
          auth_data.append({
            'id': current_user.id,
            'status': 'APPROVED_DEL',
            'datetime': str(datetime.now())
          })
          obj.authorization = auth_data
          obj.comment = self.approve_reject_comment(obj, comment, current_user)
          # self.update_audit_bf_deleted(obj)
          self.db.add(obj)

          bs = self.before_approve()
          if not bs[0]:
            return bs[1]

          self.move_data_from('_UNAUTH', '_DELETED', id)
          self.delete_unauth(id, current_user)
          self.move_data_from('', '_HISTORY', id)

          a_s = self.after_approve()
          if not a_s[0]:
            return a_s[1]

        else:

          bs = self.before_approve()
          if not bs[0]:
            return JSONResponse({
              'ok'        : False,
              'status'    : 400,
              'title'     : ___('notice', {}, lang),
              "message"   : ___('try_again_in_title', {}, lang),
              "error"     : bs[1],
              "request_id": app.state.request_id
            } , status_code = 400)

          ntf_msg = ' successfully'
          auth_obj = self.db.query(self.model).filter(self.model.id == id).first()
          auth_data.append({
            'id': current_user.id,
            'status': 'APPROVED',
            'datetime': str(datetime.now())
          })
          obj.authorization = auth_data
          obj.re_status = 'AUTH'
          obj.comment = self.approve_reject_comment(obj, comment, current_user)
          self.db.add(obj)

          if auth_obj:
            self.move_data_from('', '_HISTORY', id)

          self.move_data_from('_UNAUTH', '', id, data={'re_status' : 'AUTH'})

          bs = self.after_approve()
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

        default_message = {
          'type'       : "AUTH",
          'action'     : "APPROVE",
          'module'     : f"{self.module}",
          'record_id'  : f"{id}",
          'image'      : "",
          'title'      : "%s Authorization" % (self.module),
          'description': "%s with ID %s was approved%s by %s %s" % (self.module, id, ntf_msg, self.current_user.first_name, self.current_user.last_name),
        }
        threading.Thread(target=core_lib.push_notification,kwargs={'module': self.module, 'message': default_message}).start()

      else:
        auth_data.append({
          'id': current_user.id,
          'status': approve_status,
          'datetime': str(datetime.now())
        })
        obj.authorization = auth_data
        obj.comment = self.approve_reject_comment(obj, comment, current_user)
        self.db.add(obj)

      self.db.commit()

      return {'message': core_lib.getLang('record_authorized', lang=lang)}

    raise HTTPException(status_code=404, detail=core_lib.getLang("record_not_found", lang=lang))


  