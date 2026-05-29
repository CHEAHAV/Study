import threading
from fastapi.encoders import jsonable_encoder
from fastapi import Depends, APIRouter, HTTPException
from config import root_path, BASE_DIR, image_path
from .db import db
import core.lib as core_lib
from datetime import datetime
import time, uuid, os
from api.module.models import TBL_MODULE
from lib.render_api import render_detail,render_fail_validation
from core.logger import logger

___ = core_lib.getLang

class CRUD_REJECT:
  
  def before_reject(self):
    return True, ''

  def after_reject(self):
    return True, ''
  
  def reject_multiple(self, id, comment=None, current_user={}, bg_tasks=None, lang: str = 'en'):
    try:
      ids = id.split(',')
      for i in ids:
        self.reject(i, comment, current_user, bg_tasks, lang=lang)

      return {'message': core_lib.getLang('record_rejected', lang=lang)}

    except Exception as e:
      self.db.rollback()
      logger.error(e)
      raise e
      # raise HTTPException(status_code=500, detail="Something went wrong")

    finally:
      self.db.close()

  def reject(self, id, comment=None, current_user={}, bg_tasks=None, lang: str = ''):
    try:
      self.current_user = current_user
      self.lang = lang
      self.id = id
      modelDel = getattr(self.moduleList, str(self.model.__name__) + '_UNAUTH')
      obj = self.db.query(modelDel).filter(modelDel.id == id, modelDel.company_id==current_user.token_working_company_id).first()

      if obj:
        if current_user.id == obj.re_created_by:
          # return {'message': core_lib.getLang('error_self_reject', lang=lang)}
          return render_fail_validation(
            message = core_lib.getLang('error_self_reject', {}, lang=lang),
            errors  = {'message': core_lib.getLang('error_self_reject', {}, lang=lang)},
            lang    = lang
          )

        auth_data = list(obj.authorization) if obj.authorization else []
        noa = len(auth_data)
        is_auth = False

        for a in auth_data:
          if a['id'] == current_user.id:
            is_auth = True

        if is_auth:
          # return {'message': core_lib.getLang('error_involve_multi', lang=lang)}
          return render_fail_validation(
            message = core_lib.getLang('error_involve_multi', {}, lang=lang),
            errors  = {'message': core_lib.getLang('error_involve_multi', {}, lang=lang)},
            lang    = lang
          )

        auth_data.append({
          'id': current_user.id,
          'status': 'REJECTED',
          'datetime': str(datetime.now())
        })
        br = self.before_reject()
        if not br[0]:
          return br[1]

        obj.authorization = auth_data
        # obj.re_status = 'REJECTED'
        obj.re_deleted_at = str(datetime.now())
        obj.re_deleted_by = current_user.id
        obj.comment = self.approve_reject_comment(obj, comment, current_user)
        self.db.add(obj)
        self.move_data_from('_UNAUTH', '_REJECTED', id)

        ar = self.after_reject()
        if not ar[0]:
          return ar[1]
        
        self.db.commit()

        default_message={
          'type'       : "REJECTED",
          'action'     : "REJECT",
          'module'     : f"{self.module}",
          'record_id'  : f"{id}",
          'image'      : "",
          'title'      : "%s Rejection" % (self.module),
          'description': "%s with ID %s was rejected by %s %s" % (self.module, id, self.current_user.first_name, self.current_user.last_name),
        }
        threading.Thread(target=core_lib.push_notification,kwargs={'module': self.module, 'message': default_message}).start()

        return {'message': core_lib.getLang("record_rejected", lang=lang)}

      raise HTTPException(status_code=404, detail=core_lib.getLang("record_not_found", lang=lang))

    except Exception as e:
      self.db.rollback()
      logger.error(e)
      raise e
      # raise HTTPException(status_code=500, detail="Something went wrong")

    finally:
      self.db.close()

  