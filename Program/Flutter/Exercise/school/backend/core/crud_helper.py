

from fastapi.responses import JSONResponse
from datetime import datetime
from sqlalchemy import func, or_

from main import app
from api.user.models import TBL_USER_ROLE
from api.workflow.models import TBL_WORKFLOW_STATUS, TBL_WORKFLOW_STATUS_TRANSITION
from api.module.models import TBL_FORM_MODULE, TBL_MODULE
from api.sync_setting.schemas import SyncCondition
from api.sync_setting.models import TBL_SYNC_SETTING, TBL_SYNC_CONDITION
from lib.utils import post_sync_data
from config import SYNC_CENTRAL, CENTRAL_BASE_URL, CENTRAL_API_KEY
from core.logger import logger
import core.lib as core_lib

___ = core_lib.getLang

class CRUD_HELPER:
  
  def set_base64_fields(self, fields={}):
    self.base64_fields = fields

  def is_sync_globally_on(self) -> bool:
    return SYNC_CENTRAL and CENTRAL_BASE_URL and CENTRAL_API_KEY

  def load_sync_conditions(self):
    """Load sync settings and conditions only when needed, checking table existence."""
    # Initialize sync settings
    self.enable_sync = False
    self.sub_model_sync_include = []
    self.sync_conditions_cache = {}
    try:
      model_name = self.model.__table__.name.upper()
      db_settings = self.db.query(TBL_SYNC_SETTING).filter(
        TBL_SYNC_SETTING.model_name == model_name).first()
    except Exception as e:
      self.db.rollback()
      logger.error(f"Failed to load sync settings for module {self.module}: {str(e)}")
      db_settings = None

    if db_settings:
      setting_id = db_settings.id
      model_name = db_settings.model_name.upper()
      self.enable_sync = db_settings.enable_sync
      self.sub_model_sync_include = db_settings.sub_model_sync_include

      # Query to get all condition
      db_conditions = self.db.query(TBL_SYNC_CONDITION).filter(
        TBL_SYNC_CONDITION.parent_id == setting_id).all()
      for cond in db_conditions:
        if model_name not in self.sync_conditions_cache:
          self.sync_conditions_cache[model_name] = []

        # Add condition to thecache
        self.sync_conditions_cache[model_name].append(
          SyncCondition(
            condition_type=cond.condition_type,
            condition=cond.condition,
            operator=cond.operator,
            value=cond.value,
            logic=cond.logic,
            group_id=cond.group_id,
            args=cond.args
          )
        )

  def check_sync_conditions(self, model, record_id: str) -> bool:
    """Check if a record satisfies the sync conditions for the given model."""
    model_name = model.__tablename__.upper()
    conditions = self.sync_conditions_cache.get(model_name, [])
    if not conditions:
      return True  # No conditions means sync is allowed

    # Fetch the record
    record = self.db.query(model).filter(model.id == record_id).first()
    if not record:
      return False

    # Group conditions by group_id
    grouped_conditions = {}
    ungrouped_conditions = []
    for cond in conditions:
      if cond.group_id is not None:
        if cond.group_id not in grouped_conditions:
          grouped_conditions[cond.group_id] = []
        grouped_conditions[cond.group_id].append(cond)
      else:
        ungrouped_conditions.append(cond)

    # Build results for grouped conditions
    group_results = []
    for group_id, group_conds in grouped_conditions.items():
      group_result = False
      for cond in group_conds:
        if cond.condition_type == 'model':
          filter_ = cond.to_sqlalchemy_filter(model)
          group_result = group_result or self.db.query(model).filter(model.id == record_id, filter_).count() > 0
        elif cond.condition_type == 'function':
          group_result = group_result or cond.evaluate(record)
      if group_conds[0].logic == 'OR' and group_result:
        group_results.append(True)
      elif group_conds[0].logic == 'AND' and not group_result:
        group_results.append(False)
      else:
        group_results.append(group_result)

    # Evaluate ungrouped conditions
    ungrouped_result = True
    for cond in ungrouped_conditions:
      if cond.condition_type == 'model':
        filter_ = cond.to_sqlalchemy_filter(model)
        ungrouped_result = ungrouped_result and self.db.query(model).filter(model.id == record_id, filter_).count() > 0
      elif cond.condition_type == 'function':
        ungrouped_result = ungrouped_result and cond.evaluate(record)

    # Combine results with AND logic across groups and ungrouped
    return all(group_results) and ungrouped_result

  def sync_record_to_central(self, id):
    """
    Sync record to central if global sync is enabled, CRUD sync is enabled, and conditions are met.
    """
    if not (self.is_sync_globally_on() and self.enable_sync):
      return

    # Check conditions for main model
    if not self.check_sync_conditions(self.model, id):
      return

    # Default to sync main table
    sync_targets = [(self.model, [self.model.id == id])]
    if self.sub_model_sync_include:
      for key, sub_model in self.sub_models.items():
        if sub_model.__tablename__.upper() not in self.sub_model_sync_include:
          continue

        if hasattr(sub_model, "parent_id"):
          if self.check_sync_conditions(sub_model, id):
            sync_targets.append((sub_model, [sub_model.parent_id == id]))
        else:
          continue
    post_sync_data(sync_targets, module=self.module)

  def get_form(self, lang='en', url='', data={}, is_view_edit=False):
    return []

  def get_header(self):
    return []

  def get_footer(self):
    return []

  def get_num_of_auth(self):
    obj = self.db.query(TBL_FORM_MODULE).join(TBL_MODULE, TBL_FORM_MODULE.module_id==TBL_MODULE.id).\
    filter(TBL_FORM_MODULE.company_id==self.current_user.token_working_company_id).\
    filter(TBL_MODULE.name==self.module).\
    with_for_update().first()
    return obj.num_of_auth if obj else 0

  def move_data_from(self, source_type, destination_type, id, data={}, lang='en'):
    modelDel = getattr(self.moduleList, str(self.model.__name__) + source_type)
    working_company_id = self.current_user.token_working_company_id
    obj = self.db.query(modelDel).filter(modelDel.id == id, modelDel.company_id==working_company_id)
    r_obj = obj.first()

    if (r_obj):
      ObjList = []
      DataDict = {}

      for column in self.model.__table__.columns:
        DataDict.update({column.name: getattr(r_obj, str(column.name))})

      DataDict.update(data)
      ModelObj = getattr(self.moduleList, str(self.model.__name__) + destination_type)
      DataEntry = ModelObj(**DataDict)
      ObjList.append(DataEntry)

      for sm in self.sub_models.values():
        modelObj = getattr(self.moduleList, str(sm.__name__) + destination_type)
        if source_type:
          sm = getattr(self.moduleList, str(sm.__name__) + source_type)
          
        s_objs = self.db.query(sm).filter(sm.parent_id == id, sm.company_id==working_company_id).all()
        
        for s_obj in s_objs:
          DataDict = {}
          for column in sm.__table__.columns:
            DataDict.update({column.name: getattr(s_obj, str(column.name))})

          DataEntry = modelObj(**DataDict)
          ObjList.append(DataEntry)

        self.db.query(sm).filter(sm.parent_id == id, sm.company_id==working_company_id).delete()

      obj.delete()
      self.db.add_all(ObjList)
      return True, 'Record was moved successfully'

    return False, core_lib.getLang("record_not_found", lang=lang)

  def copy_data_from(self, source_type, destination_type, id, data={}, filters={}):
    modelDel = getattr(self.moduleList, str(self.model.__name__) + source_type)
    working_company_id = self.current_user.token_working_company_id
    f_arr = [modelDel.id == id,modelDel.company_id == working_company_id]
    
    if filters:
      for f,v in filters.items():
        f_arr.append(getattr(modelDel,f)==v)
        
    obj = self.db.query(modelDel).filter(*f_arr)
    
    if (obj.first()):
      ObjList = []
      DataDict = {}

      for column in self.model.__table__.columns:
        DataDict.update({column.name: getattr(obj.first(), str(column.name))})
      
      DataDict.update(data)
      ModelObj = getattr(self.moduleList, str(self.model.__name__) + destination_type)
      DataEntry = ModelObj(**DataDict)
      ObjList.append(DataEntry)

      for sm in self.sub_models.values():
        modelObj = getattr(self.moduleList, str(sm.__name__) + destination_type)
        if source_type:
          sm = getattr(self.moduleList, str(sm.__name__) + source_type)
          
        s_objs = self.db.query(sm).filter(sm.parent_id == id, sm.company_id==working_company_id).all()

        for s_obj in s_objs:
          DataDict = {}
          for column in sm.__table__.columns:
            DataDict.update({column.name: getattr(s_obj, str(column.name))})

          DataEntry = modelObj(**DataDict)
          ObjList.append(DataEntry)

      self.db.add_all(ObjList)

      return True, 'Record was copied successfully'

    return False, 'Record not found'

  def permission_message(self, current_user):
    return JSONResponse({
      "ok": False,
      "status": 400,
      "title": self.module,
      "message": core_lib.getLang('permission_denied', lang=current_user.language),
      "error": {},
      "data": {
        self.module.lower().replace(" ", "_"): [],
        "meta_data": {}
      },
      "redirect_url": "",
      "request_id": ""
    }, status_code=400)
  
  def success_message(self, message, data=[], meta_data={}, lang='en'):
    return JSONResponse({
      "ok": True,
      "status": 200,
      "title": self.module,
      "message": core_lib.getLang(message, lang=lang),
      "error": {},
      "data": {
        self.module.lower().replace(" ", "_"): data,
        "meta_data": meta_data
      },
      "redirect_url": "",
      "request_id": app.state.request_id
    }, status_code=200)
  
  def list_response(self, res_data, summary, total_record, total_page, current_page, size, lang='en'):
    return {
      'ok'     : True,
      'status' : 200,
      'title'  : self.module,
      "message": core_lib.getLang('data_retrieved_successful', lang=lang),
      "error"  : {},
      'data'   : {
        'lists'    : res_data,
        'summary'  : summary,
        "meta_data": {
          'total'       : total_record,
          'total_page'  : total_page,
          'current_page': current_page,
          'size'        : size,
        },
      },
      "redirect_url": "",
      "request_id"  : app.state.request_id
    }

  def execute_workflow_status(self):
    module = self.db.query(TBL_MODULE).filter(TBL_MODULE.name == self.module).first()
    if not module:
      return True, ''
      
    obj = self.db.query(TBL_WORKFLOW_STATUS).filter(TBL_WORKFLOW_STATUS.module_id == module.id).first()
    if obj:
      role_obj = self.db.query(TBL_USER_ROLE.parent_id, func.array_agg(TBL_USER_ROLE.role_id).label('role_ids')).\
                  filter(TBL_USER_ROLE.parent_id==self.current_user.id).\
                  group_by(TBL_USER_ROLE.parent_id).\
                  first()
      filters = [
          TBL_WORKFLOW_STATUS_TRANSITION.role_ids.like(f"%{role}%") for role in role_obj.role_ids
      ]
      prev_status = 'New'
      flow_status_field = obj.status_field if obj.status_field else 'flow_status'

      main_model = self.model
      if module.num_of_auth > 0:
        main_model = getattr(self.moduleList, str(self.model.__name__) + '_UNAUTH')
      
      m_obj = self.db.query(main_model).filter(main_model.id == self.item.get('id')).first()
      status_detail = []

      if m_obj:
        prev_status = getattr(m_obj, flow_status_field) if getattr(m_obj, flow_status_field) else 'New'
        status_detail = getattr(m_obj, 'status_detail')
        if not status_detail:
          status_detail = []

      wf = self.db.query(TBL_WORKFLOW_STATUS_TRANSITION).\
        filter(TBL_WORKFLOW_STATUS_TRANSITION.parent_id == obj.id).\
        filter(TBL_WORKFLOW_STATUS_TRANSITION.current_status == prev_status).\
        filter(or_(*filters)).\
        first()
      
      flow_status = self.item.get(flow_status_field, 'New') if self.item.get(flow_status_field, 'New') else 'New'
      if prev_status != flow_status:
        status_detail.append({
          'status': flow_status,
          'reason_id': self.item.get('status_reason_id', ''),
          'reason_desc': self.item.get('status_reason_desc', ''),
          'user_id': self.current_user.id,
          'datetime': str(datetime.now().strftime('%Y-%m-%d %H:%M:%S'))
        })
    
      self.item.pop('status_reason_id', None)
      self.item.pop('status_reason_desc', None)
      self.item['status_detail'] = status_detail
      self.item[flow_status_field] = flow_status

      if wf :
        # print(flow_status,prev_status,'**',wf.allowed_status.split(','))
        if not flow_status in wf.allowed_status.split(','):
          return False, {flow_status_field:'Status do not allowed for this workflow transition'}
        
      else:
        return False, {flow_status_field:'No workflow transition found for this record'}

    return True, ''
  