
import threading
from fastapi import HTTPException
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from api.system_date.models import TBL_SYSTEM_DATE
from config import root_path, BASE_DIR, image_path
from .db import db
import core.lib as core_lib
from datetime import datetime
import time, uuid, os, ast, re
from api.module.models import TBL_MODULE
from lib.render_api import render_detail, response_msg
from core.logger import logger
from main import app
___ = core_lib.getLang

class CRUD_POST:
  
  def before_save(self):
    return True, ''

  def after_save(self):
    return True, ''
  
  def post(self, item, sub_item=None, current_user={}, bg_tasks=None, schema=None, lang='en'):
    try:
      self.item         = item
      self.lang         = lang
      self.sub_item     = sub_item
      self.current_user = current_user
      
      id = ''
      if 'id' in item and item['id']:
        id = item['id']
      else:
        working_company_id = self.company_id if self.company_id else current_user.token_working_company_id
        id = core_lib.get_module_id(db, self.module, working_company_id)

      self.id = id
      
      v_obj = self.db.query(self.model).filter(
        self.model.id == id,
        self.model.company_id == current_user.token_working_company_id
      ).first()
      if v_obj:
        return render_detail(status=False, title=___('notice', {}, lang), module='data', 
                             message=___('record_id_already_exist', {'id':id}, lang), 
                             error={'id':___('record_id_already_exist', {'id':id}, lang)}
                            )
      
      else:
        modelDel = getattr(self.moduleList, str(self.model.__name__) + "_DELETED")
        v_obj = self.db.query(modelDel).filter(
          modelDel.id == id,
          modelDel.company_id == current_user.token_working_company_id
        ).first()
        if v_obj:
          return render_detail(status=False, title=___('notice', {}, lang), module='data', 
                             message=___('record_id_already_exist', {'id':id}, lang), 
                             error={'id':___('record_id_already_exist', {'id':id}, lang)}
                            )
      
      # Get form data
      data = dict(self.item)
      data.update(dict(is_manual_validation=True, id=id, lang=lang, current_user=jsonable_encoder(current_user)))
      # Re-validation with language
      # schema(**data)

      re_status    = 'AUTH'
      re_type      = ''
      ntf_msg      = ''
      message      = 'record_saved'
      main_model   = self.model
      auth_data    = []
      datetime_now = str(datetime.now())
      core_lib.set_user_activity_log(self.db, current_user, self.module, 'C', {'id': id}, direct_commit=False)
      
      if self.get_num_of_auth():
        main_model = getattr(self.moduleList, str(self.model.__name__) + '_UNAUTH')
        re_status  = 'CREATE'
        re_type    = '_UNAUTH'
        message    = 'record_saved_as_unau'
        ntf_msg    = ' as unauthorized record'

      else:
        auth_data.append({
          'id'      : current_user.id,
          'status'  : 'APPROVED',
          'datetime': datetime_now
        })
        
      system_date_obj = self.db.query(TBL_SYSTEM_DATE).filter(
        TBL_SYSTEM_DATE.company_id == current_user.token_working_company_id
      ).first()
      if not system_date_obj:
        system_date_obj = TBL_SYSTEM_DATE(
          id                  = 'HQ',
          current_system_date = datetime.now(),
          company_id          = current_user.token_working_company_id,
          re_created_by       = current_user.id,
          re_created_at       = datetime.now(),
          branch_id           = 'HQ'
        )
        self.db.add(system_date_obj)

      Dict = {
        'id'           : id,
        're_version'   : 0,
        'authorization': auth_data,
        're_status'    : re_status,
        're_created_by': current_user.id,
        're_created_at': datetime_now,
        're_updated_by': current_user.id,
        're_updated_at': datetime_now,
        'system_date'  : system_date_obj.current_system_date,
        'company_id'   : current_user.token_working_company_id,
        'branch_id'    : current_user.token_working_branch_id,
      }

      self.item.update(Dict)
      
      bs = self.before_save()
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

      for f, opt in self.base64_fields.items():
        if f in self.item:
          v = core_lib.save_base64_image(self.item[f], opt)
          self.item[f] = v
          self.created_images.append(v)

      obj = main_model(**self.item)
      self.db.add(obj)
      
      if self.sub_item:
        
        for sub_item_key, list_sub_item in self.sub_item.items():
          
          sub_model = self.sub_models[sub_item_key]
          id_count = 0

          if list_sub_item:
            if self.get_num_of_auth():
              sub_model = getattr(self.moduleList, str(sub_model.__name__) + '_UNAUTH')
            # s_uuid = str(uuid.uuid4()).replace('-', '')
            s_uuid = str(self.id).replace('-', '')
            for st in list_sub_item:
              id_count += 1
              st.update(Dict)
              st.update({'parent_id': id, 'id': '%s_%s' % (id_count, s_uuid)})

              # for f, opt in self.base64_fields.items():
              #   if f in st:
              #     v = core_lib.save_base64_image(st[f], opt)
              #     self.created_images.append(v)
              #     st[f] = v

              s_obj = sub_model(**st)
              self.db.add(s_obj)

      a_s = self.after_save()
      if not a_s[0]:
        return JSONResponse({
          'ok'        : False,
          'status'    : 400,
          'title'     : ___('notice', {}, lang),
          "message"   : ___('try_again_in_title', {}, lang),
          "error"     : a_s[1],
          "request_id": app.state.request_id
        } , status_code = 400)

      # Check if the module is sync enabled
      self.load_sync_conditions()
      self.sync_record_to_central(self.id)
        
      self.db.commit()

      def get_type():
        return re.sub(r'_', '', re_type if re_type else 'AUTH')

      default_message = {
        'type': get_type(),
        'action': "CREATE",
        'module': f"{self.module}",
        'record_id': f"{id}",
        'image': "",
        'title': "%s Creation" % (self.module),
        'description': "%s with ID %s was created%s by %s %s" % (self.module, id, ntf_msg, self.current_user.first_name, self.current_user.last_name),
      }
      threading.Thread(target=core_lib.push_notification,kwargs={'module': self.module, 'message': default_message}).start()
      # obj = self.success_message(message, lang=lang)
      obj = self.view_item(id, re_type, current_user=current_user, lang=lang, message=message)
      return obj
    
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
      logger.error(e)
      self.db.rollback()
      
      # for v in self.created_images:
      #   v = BASE_DIR + '/static/images/' + self.item.get(f, '')
      #   if self.item.get(f, '') and os.path.exists(v):
      #     os.remove(v)

      #   v5 = BASE_DIR + '/static/images/i500/' + self.item.get(f, '')
      #   if self.item.get(f, '') and os.path.exists(v5):
      #     os.remove(v5)

      #   v2 = BASE_DIR + '/static/images/i200/' + self.item.get(f, '')
      #   if self.item.get(f, '') and os.path.exists(v2):
      #     os.remove(v2)

      #   v = BASE_DIR + '/static/images/' + self.sub_item.get(f, '')
      #   if self.sub_item.get(f, '') and os.path.exists(v):
      #     os.remove(v)

      #   v5 = BASE_DIR + '/static/images/i500/' + self.sub_item.get(f, '')
      #   if self.sub_item.get(f, '') and os.path.exists(v5):
      #     os.remove(v5)

      #   v2 = BASE_DIR + '/static/images/i200/' + self.sub_item.get(f, '')
      #   if self.sub_item.get(f, '') and os.path.exists(v2):
      #     os.remove(v2)

      # if os.getenv('ENVIROMENT') == 'dev':
      #   return response_msg(status=False, title=___('notice', {}, lang), msg=str(e), code=500, error={}, data={})
      # else:
      raise e
      # raise HTTPException(status_code=500, detail="Something went wrong")

    finally:
      self.db.close()

  