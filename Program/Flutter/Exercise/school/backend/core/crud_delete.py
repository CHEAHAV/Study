
import threading
from fastapi.encoders import jsonable_encoder
from fastapi import Depends, APIRouter, HTTPException
from fastapi.responses import JSONResponse
from config import root_path, BASE_DIR, image_path
from .db import db
import core.lib as core_lib
from datetime import datetime
import time, uuid, os
from api.module.models import TBL_MODULE
from lib.render_api import render_detail
from core.logger import logger
from main import app
___ = core_lib.getLang

class CRUD_DELETE:
  
  def before_delete(self):
    return True, ''

  def after_delete(self):
    return True, ''

  def delete_multiple(self, id, re_type, current_user={}, bg_tasks=None, lang='en'):
    try:
      ids = id.split(',')
      for i in ids:
        self.delete(i, re_type, current_user, bg_tasks, lang=lang)

      return {'message': core_lib.getLang('record_deleted', lang=lang)}

    except Exception as e:
      logger.error(e)
      self.db.rollback()
      raise e
      # raise HTTPException(status_code=500, detail="Something went wrong")

    finally:
      self.db.close()

  def delete(self, id, re_type, current_user={}, bg_tasks=None, lang='en'):
    try:
      self.id = id
      self.lang = lang
      self.current_user = current_user
      
      if re_type == 'UNAUTH':
        obj = self.delete_unauth(id, current_user)
        if obj[0]:
          self.db.commit()
          return obj[1]
        else:
          raise HTTPException(status_code=404, detail=obj[1])

      if self.get_num_of_auth():
        data = {
          'authorization': [],
          're_deleted_by': current_user.id,
          're_deleted_at': datetime.now(),
          're_status': 'DELETE'
        }
        self.delete_unauth(id, current_user)
        ntf_msg = ' as unauthorized record'
        obj = self.copy_data_from('', '_UNAUTH', id, data)

        if obj[0]:
          msg = 'record_deleted_as_unau'

        else:
          raise HTTPException(status_code=404, detail=obj[1])

      else:
        bd = self.before_delete()
        if not bd[0]:
          return JSONResponse({
            'ok': False,
            'status': 400,
            'title': ___('notice', {}, lang),
            "message": ___('try_again_in_title', {}, lang),
            "error": bd[1],
            "request_id": app.state.request_id
          } , status_code = 400)
        
        obj = self.db.query(self.model).filter(self.model.id == id).first()
        hm = getattr(self.moduleList, str(self.model.__name__) + '_HISTORY')
        h_obj = self.db.query(hm.re_version).filter(hm.id == id).order_by(hm.re_version.desc()).first()
        # r_v = int(h_obj.re_version if h_obj else obj.re_version) + 1
        r_v = int(obj.first().re_version) + 1
        if h_obj and r_v < int(h_obj.re_version): 
          r_v = int(h_obj.re_version) + 1

        ntf_msg = ' successfully'
        data = {'re_deleted_by': current_user.id, 're_deleted_at': datetime.now(), 're_version': r_v}
        self.copy_data_from('', '_HISTORY', id, {'re_version': r_v})
        res = self.move_data_from('', '_DELETED', id, data, lang=lang)

        if res[0]:
          msg = 'record_deleted'

        else:
          raise HTTPException(status_code=404, detail=res[1])
        
        ad = self.after_delete()
        if not ad[0]:
          return JSONResponse({
            'ok': False,
            'status': 400,
            'title': ___('notice', {}, lang),
            "message": ___('try_again_in_title', {}, lang),
            "error": ad[1],
            "request_id": app.state.request_id
          } , status_code = 400)

      default_message={
        'type'       : "DELETED",
        'action'     : "DELETE",
        'module'     : f"{self.module}",
        'record_id'  : f"{id}",
        'image'      : "",
        'title'      : "%s Deletion" % (self.module),
        'description': "%s with ID %s was deleted %s by %s %s" % (self.module, id, ntf_msg, self.current_user.first_name, self.current_user.last_name),
      }
      threading.Thread(target=core_lib.push_notification,kwargs={'module': self.module, 'message': default_message}).start()

      self.db.commit()
      return {'message': core_lib.getLang(msg, lang=lang)}

    except Exception as e:
      self.db.rollback()
      logger.error(e)
      raise e
      # raise HTTPException(status_code=500, detail="Something went wrong")

    finally:
      self.db.close()

  def delete_unauth(self, id, current_user):
    model = getattr(self.moduleList, str(self.model.__name__) + '_UNAUTH')
    obj = self.db.query(model).filter(model.id == id, model.company_id==current_user.token_working_company_id)

    if (obj.first()):
      obj.delete()
      for sm in self.sub_models.values():
        s_model = getattr(self.moduleList, str(sm.__name__) + '_UNAUTH')
        s_objs = self.db.query(s_model).filter(s_model.parent_id == id).delete()

      return True, core_lib.getLang("record_deleted", lang=current_user.language)

    else:
      return False, core_lib.getLang("record_not_found", lang=current_user.language)

  