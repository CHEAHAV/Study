
import threading
from fastapi.encoders import jsonable_encoder
from fastapi import Depends, APIRouter, HTTPException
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

class CRUD_RESTORE:
  
  def before_restore(self):
    return True, ''

  def after_restore(self):
    return True, ''

  def restore_multiple(self, id, re_type, current_user={}, bg_tasks=None, lang='en'):
    try:
      ids = id.split(',')
      for i in ids:
        self.restore(i, re_type, current_user, bg_tasks, lang=lang)

      return {'message': core_lib.getLang('record_restored', lang=lang)}

    except Exception as e:
      logger.error(e)
      self.db.rollback()
      raise e
      # raise HTTPException(status_code=500, detail="Something went wrong")

    finally:
      self.db.close()

  def restore(self, id, record_type, current_user={}, bg_tasks=None, lang='en',
    re_version=None,
    re_deleted_at=None
  ):
    try:
      self.id = id
      self.lang = lang
      self.current_user = current_user

      if self.get_num_of_auth():
        data = {
          'authorization': [],
          're_created_by': current_user.id,
          're_created_at': datetime.now(),
          're_status': 'RESTORE'
        }
        self.delete_unauth(id, current_user)
        ntf_msg = ' as unauthorized record'
        
        if record_type == 'HISTORY':
          obj = self.copy_data_from('_HISTORY', '_UNAUTH', id, filters=data.update({'re_version': re_version}))
        elif record_type == 'DELETED':
          obj = self.copy_data_from('_DELETED', '_UNAUTH', id, filters={'re_version': re_version})
        elif record_type == 'REJECTED':
          obj = self.copy_data_from('_REJECTED', '_UNAUTH', id, filters={'re_version': re_version, 're_deleted_at': re_deleted_at})

        if obj[0]:
          msg = 'record_restored_as_unau'

        else:
          raise HTTPException(status_code=404, detail=obj[1])

      else:
        bd = self.before_restore()
        if not bd[0]:
          return bd[1]
        
        ntf_msg = ' successfully'

        model = getattr(self.moduleList, str(self.model.__name__) + '_HISTORY')
        v_obj = self.db.query(model).filter(
          model.id == id,
          model.company_id==current_user.token_working_company_id
        ).\
        order_by(model.re_version.desc()).\
        first()
        version = v_obj.re_version + 1 if v_obj and v_obj.re_version else '1'
        
        l_obj = self.db.query(self.model).filter(
          self.model.id == id,
          self.model.company_id==current_user.token_working_company_id
        ).first()
        if l_obj and l_obj.re_version >= version:
          version = int(l_obj.re_version) + 1
          self.move_data_from('', '_HISTORY', id, data={'re_version': l_obj.re_version})

        if record_type == 'HISTORY':
          obj = self.copy_data_from('_HISTORY', '', id, data={'re_version':version}, filters={'re_version': re_version})
        elif record_type == 'DELETED':
          obj = self.copy_data_from('_DELETED', '', id, data={'re_version':version}, filters={'re_version': re_version})
        elif record_type == 'REJECTED':
          obj = self.copy_data_from('_REJECTED', '_UNAUTH', id, data={'re_version':version}, filters={'re_version': re_version, 're_deleted_at': re_deleted_at})
        
        if obj[0]:
          msg = 'record_restored'

        else:
          raise HTTPException(status_code=404, detail=obj[1])
        
        ad = self.after_restore()
        if not ad[0]:
          return ad[1]

      self.db.commit()
      
      default_message = {
        'type'       : "RESTORE",
        'action'     : "RESTORE",
        'module'     : f"{self.module}",
        'record_id'  : f"{id}",
        'image'      : "%s/static/images/default/MLVT.svg" % (os.getenv('APP_URL')),
        'title'      : "%s Deletion" % (self.module),
        'description': "%s with ID %s was restored %s by %s %s" % (self.module, id, ntf_msg, self.current_user.first_name, self.current_user.last_name),
      }
      threading.Thread(target=core_lib.push_notification,kwargs={'module': self.module, 'message': default_message}).start()

      return {'message': core_lib.getLang(msg, lang=lang)}

    except Exception as e:
      self.db.rollback()
      logger.error(e)
      raise e

    finally:
      self.db.close()
