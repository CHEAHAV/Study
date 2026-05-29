import asyncio
import json
import time
import uuid, csv
import base64, os, io
import requests
import pandas as pd
from typing import List, Tuple
from datetime import datetime
from PIL import Image
from sqlalchemy import func, cast, String, or_, case, text
from resizeimage import resizeimage
from io import BytesIO, StringIO
from openpyxl.styles import Alignment, PatternFill, Font
from fastapi import HTTPException, status
from fastapi.encoders import jsonable_encoder
from api.module.models import TBL_FORM_MODULE, TBL_MODULE
from fastapi.responses import StreamingResponse
from api.workflow.models import *
from api.role.models import *
from api.user.models import *
from api.notification.models import *
# from .db import db
from config import root_path
from core.db_session import SessionLocal
from lib.upload_lib import move_file_to_s3
from api.province.models import TBL_PROVINCE
from api.district.models import TBL_DISTRICT
from api.commune.models import TBL_COMMUNE
from api.village.models import TBL_VILLAGE
from core.websocket import PlayloadMessage, manager
from core.logger import logger

def getLang(key, params={}, lang='en'):
  langFile = __import__("language.%s"%lang)
  return getattr(langFile, lang).Lang.get(key,key).format(**params)

def execute_workflow(db, module, user, item=None):
  '''
  Check user permission to approve or reject
  '''
  m_obj = db.query(TBL_FORM_MODULE).\
    join(TBL_MODULE, TBL_FORM_MODULE.module_id==TBL_MODULE.id).\
    filter(TBL_FORM_MODULE.company_id==user.token_working_company_id).\
    filter(TBL_MODULE.name==module).\
    first()
  
  if m_obj:
    obj = db.query(TBL_WORKFLOW).\
      filter(
        TBL_WORKFLOW.module_id==m_obj.id,
        TBL_WORKFLOW.company_id==user.token_working_company_id
      ).first()
    
    if obj:
      role_obj = db.query(TBL_USER_LOCATION_ASSIGNMENT.user_id, func.array_agg(TBL_USER_LOCATION_ASSIGNMENT.role_id).label('role_id')).\
                  filter(TBL_USER_LOCATION_ASSIGNMENT.user_id==user.id).\
                  filter(TBL_USER_LOCATION_ASSIGNMENT.accessible_company_id==user.token_working_company_id).\
                  group_by(TBL_USER_LOCATION_ASSIGNMENT.user_id).\
                  first()
      
      if role_obj:
        #[['Field','CoditionOperator','CoditionValue','FieldLabel']]
        wf_obj = db.query(TBL_WORKFLOW_DETAIL).\
          filter(TBL_WORKFLOW_DETAIL.role_id.in_(role_obj.role_id)).\
          filter(TBL_WORKFLOW_DETAIL.company_id==user.token_working_company_id).\
          order_by(TBL_WORKFLOW_DETAIL.num_of_auth.asc()).first()
        
        if wf_obj:
          auth_data = list(item.authorization) if item.authorization else []
          if wf_obj.auth_order and wf_obj.auth_order != len(auth_data):
            raise ValueError({'id':'User cannot authorize in order step'})
          
          condition = []
          if wf_obj.role_condition:
            condition = list(wf_obj.role_condition)
            
          elif obj.condition:
            condition = list(wf_obj.condition)
          
          check_workflow_condition(condition,item)

          return wf_obj.num_of_auth if wf_obj else m_obj.num_of_auth, wf_obj.auth_status
          
        else:
          condition = list(obj.condition)
          check_workflow_condition(condition,item)
          
          return m_obj.num_of_auth, 'APPROVED'
        
  return m_obj.num_of_auth if m_obj else 0, 'APPROVED'


def check_workflow_condition(condition,item):
  for cdt in condition:
    val = getattr(item, cdt[0])
    if cdt[1] == '==':
      if val != cdt[2]:
        raise ValueError({cdt[0]:'You cannot approve whenever %s is not equal %s'%(cdt[3], cdt[2])})

    if cdt[1] == '<=':
      if val > cdt[2]:
        raise ValueError({cdt[0]:'You cannot approve whenever %s is greater than %s'%(cdt[3], cdt[2])})

    if cdt[1] == '>=':
      if val < cdt[2]:
        raise ValueError({cdt[0]:'You cannot approve whenever %s is less than  %s'%(cdt[3], cdt[2])})

    if cdt[1] == '<':
      if val >= cdt[2]:
        raise ValueError({cdt[0]:'You cannot approve whenever %s is greater than or equal %s'%(cdt[3], cdt[2])})
    
    if cdt[1] == '>':
      if val <= cdt[2]:
        raise ValueError({cdt[0]:'You cannot approve whenever %s is less than or equal %s'%(cdt[3], cdt[2])})
  
    if cdt[1] == 'in':
      if val not in cdt[2].split(','):
        raise ValueError({cdt[0]:'You cannot approve whenever %s is not in list %s'%(cdt[3], cdt[2])})

    if cdt[1] == 'not in':
      if val in cdt[2].split(','):
        raise ValueError({cdt[0]:'You cannot approve whenever %s is in list %s'%(cdt[3], cdt[2])})


# def get_module_id(db, module, company_id='', id=''):
  
#   if id:
#     return id

#   obj = db.query(TBL_FORM_MODULE).\
#     join(TBL_MODULE, TBL_FORM_MODULE.module_id==TBL_MODULE.id).\
#     filter(TBL_FORM_MODULE.company_id==company_id).\
#     filter(TBL_MODULE.name==module).\
#     with_for_update().first()
#   print('-------------------',obj,company_id,module)
#   if obj:
#     print('==========================',obj.id_type)
#     # time.strftime('%Y-%m-%d %H:%M:%S')
#     if obj.id_type == 'Sequencial':
#       obj.id_index = obj.id_index + 1
#       id_date      = ''

#       if obj.id_date_format:
#         id_date = time.strftime(obj.id_date_format)

#       id = '%s%s%s'%(obj.id_prefix, id_date, str(obj.id_index).zfill(obj.id_serial_length))


#     elif obj.id_type == 'SequencialByDay':
#       c_date = time.strftime('%Y-%m-%d')

#       if obj.id_prev_date != c_date:
#         obj.id_index = 1
#         obj.id_prev_date = c_date

#       else:
#         obj.id_index = obj.id_index + 1
      
#       id_date = ''
#       if obj.id_date_format:
#         id_date = time.strftime(obj.id_date_format)

#       id = '%s%s%s'%(obj.id_prefix, id_date, str(obj.id_index).zfill(obj.id_serial_length))


#     elif obj.id_type == 'SequencialByMonth':
#       c_date = time.strftime('%Y-%m-%d')
#       p_date = obj.id_prev_date if obj.id_prev_date else c_date

#       if datetime.strptime(p_date, "%Y-%m") != datetime.strptime(c_date, "%Y-%m"):
#         obj.id_index = 1
#         obj.id_prev_date = c_date

#       else:
#         obj.id_index = obj.id_index + 1
      
#       id_date = ''
#       if obj.id_date_format:
#         id_date = time.strftime(obj.id_date_format)

#       id = '%s%s%s'%(obj.id_prefix, id_date, str(obj.id_index).zfill(obj.id_serial_length))


#     elif obj.id_type == 'SequencialByYear':
#       c_date = time.strftime('%Y-%m-%d')
#       p_date = obj.id_prev_date if obj.id_prev_date else c_date

#       if datetime.strptime(p_date, "%Y") != datetime.strptime(c_date, "%Y"):
#         obj.id_index = 1
#         obj.id_prev_date = c_date

#       else:
#         obj.id_index = obj.id_index + 1

#       id_date = ''
#       if obj.id_date_format:
#         id_date = time.strftime(obj.id_date_format)

#       id = '%s%s%s'%(obj.id_prefix, id_date, str(obj.id_index).zfill(obj.id_serial_length))
      

#     else:
#       id = str(uuid.uuid4())
    
#     db.add(obj)
#     db.commit()

#   else:
#     id = str(uuid.uuid4())

#   return id

def get_module_id(db, module, company_id='', id=''):

    if id:
        return id

    sql = text("""
    UPDATE tbl_form_module fm
    SET 
        id_index = CASE 
            WHEN fm.id_type = 'SequencialByDay' 
                 AND fm.id_prev_date != CURRENT_DATE THEN 1
            WHEN fm.id_type = 'SequencialByMonth'
                 AND to_char(fm.id_prev_date, 'YYYY-MM') != to_char(CURRENT_DATE, 'YYYY-MM') THEN 1
            WHEN fm.id_type = 'SequencialByYear'
                 AND to_char(fm.id_prev_date, 'YYYY') != to_char(CURRENT_DATE, 'YYYY') THEN 1
            ELSE fm.id_index + 1
        END,
        id_prev_date = CURRENT_DATE
    FROM tbl_module m
    WHERE fm.module_id = m.id
      AND fm.company_id = :company_id
      AND m.name = :module
    RETURNING fm.id_prefix, fm.id_index, fm.id_serial_length, fm.id_date_format, fm.id_type
    """)

    result = db.execute(sql, {
        "company_id": company_id,
        "module": module
    }).first()

    if not result:
        return str(uuid.uuid4())

    prefix, index, length, date_fmt, id_type = result

    id_date = ""
    if date_fmt:
        id_date = time.strftime(date_fmt)

    new_id = f"{prefix}{id_date}{str(index).zfill(length)}"

    db.commit()

    return new_id


def check_role_permission(db, user_obj, module, permission):
  '''
  VL VH VU VD VR LL LH LU LD LR C U D A R P ALL
  SA: self autorize 
  VM: view mask data
  '''
  # print(user_id, module, permission)
  # return True
  if check_is_superuser(db, user_obj):
    return True,['ALL']

  print('Module: ', module)
  print('Permission: ', permission)
  print('User ID: ', user_obj.id)

  obj = db.query(
          TBL_USER_LOCATION_ASSIGNMENT.user_id,
          func.string_agg(TBL_ROLE_MODULE.permission, ' ').label('permission')  
        ).\
        outerjoin(TBL_ROLE, TBL_ROLE.id == TBL_USER_LOCATION_ASSIGNMENT.role_id).\
        outerjoin(TBL_ROLE_MODULE, TBL_ROLE_MODULE.parent_id == TBL_ROLE.id).\
        outerjoin(TBL_MODULE, TBL_MODULE.id == TBL_ROLE_MODULE.module_id).\
        filter(TBL_USER_LOCATION_ASSIGNMENT.user_id == user_obj.id).\
        filter(TBL_MODULE.name == module).\
        group_by(TBL_USER_LOCATION_ASSIGNMENT.user_id).first()
  
  print('Obj: ', obj)
  if obj:
    ps = obj.permission.split(' ')
    print('Permission: ', ps)
    print('Is Permission: ', permission in ps or 'ALL' in ps)
    if permission in ps or 'ALL' in ps:
      print('Permission: ', permission)
      return True, ps 

  return False,[]


def save_base64_image(data, opt={}, prev_img=''):
  #https://pypi.org/project/python-resize-image/
  datas = data.split(';base64,')
  
  if len(datas)<2: return prev_img if prev_img else '' 

  d64   = datas[1]
  ext   = datas[0].split('/')[1]
  content_type = 'image/%s'%ext

  d_path = '%s/'%opt['file_path'] if 'file_path' in opt and opt['file_path'] else ''
  # d_path= datetime.now().strftime('%Y%m%d')

  name  = '%s.%s'%(uuid.uuid4(), ext)

  if not os.path.exists(root_path + '/static/images/'+d_path):
    os.makedirs(root_path + '/static/images/'+d_path)

  # image = open(root_path + '/static/images/' + name, 'wb')
  # image_64_decode = base64.b64decode(d64) 
  # image.write(image_64_decode)
  # image.close()
  
  img = Image.open(io.BytesIO(base64.b64decode(d64)))
  imgr = resizeimage.resize_thumbnail(img, [1920, 1080])
  imgr.save(root_path + f'/static/images/{d_path}' + name, img.format)
    
  if 'resize' in opt and opt['resize'] == True:
    image = open(root_path + f'/static/images/{d_path}' + name, 'rb')
    img = Image.open(image)

    if not os.path.exists(root_path + '/static/images/i500/'+d_path):
      os.makedirs(root_path + '/static/images/i500/'+d_path)
      os.makedirs(root_path + '/static/images/i200/'+d_path)

    img5 = resizeimage.resize_thumbnail(img, [500, 500])
    img5.save(root_path + f'/static/images/i500/{d_path}' + name, img.format)
    img2 = resizeimage.resize_thumbnail(img, [200, 200])
    img2.save(root_path + f'/static/images/i200/{d_path}' + name, img.format)
    image.close()
    
    move_file_to_s3(root_path + f'/static/images/i500/{d_path}' + name, f'images/{d_path}', name, {'ContentType':content_type})
    move_file_to_s3(root_path + f'/static/images/i200/{d_path}' + name, f'images/{d_path}', name, {'ContentType':content_type})
    
  move_file_to_s3(root_path + f'/static/images/{d_path}' + name, f'images/{d_path}', name, {'ContentType':content_type})
  
  return name


def check_is_superuser(db, current_user):
  '''
  User can view all records if hold role as superuser or role that has not set view personal
  '''
  obj = db.query(TBL_USER).\
        outerjoin(TBL_USER_LOCATION_ASSIGNMENT, TBL_USER.id == TBL_USER_LOCATION_ASSIGNMENT.user_id).\
        join(TBL_ROLE, TBL_ROLE.id==TBL_USER_LOCATION_ASSIGNMENT.role_id).\
        filter(TBL_USER.id==current_user.id).\
        filter(TBL_ROLE.is_superuser==True).\
        first()
        # filter(TBL_USER_LOCATION_ASSIGNMENT.accessible_company_id==current_user.token_working_company_id).\
  
  if obj:
    return True 

  return False

def check_role_view_all(db, current_user, module):
  '''
  User can view all records if hold role as superuser or role that has not set view personal
  '''
  user_id = current_user.id

  if check_is_superuser(db, current_user):
    return True

  obj = db.query(
          TBL_USER_LOCATION_ASSIGNMENT.user_id,
          TBL_ROLE_MODULE.permission
        ).\
        outerjoin(TBL_ROLE, TBL_ROLE.id == TBL_USER_LOCATION_ASSIGNMENT.role_id).\
        outerjoin(TBL_ROLE_MODULE, TBL_ROLE_MODULE.parent_id == TBL_ROLE.id).\
        outerjoin(TBL_MODULE, TBL_MODULE.id == TBL_ROLE_MODULE.module_id).\
        filter(TBL_USER_LOCATION_ASSIGNMENT.user_id == user_id).\
        filter(TBL_USER_LOCATION_ASSIGNMENT.accessible_company_id == current_user.token_working_company_id).\
        filter(TBL_MODULE.name == module).\
        all()
        
  status = False
  for ps in obj:
    if 'P' in ps.permission.split():
      status = True

  return status


def push_notification(module, message={}):
  db = SessionLocal()
  mObj= db.query(TBL_MODULE).filter(TBL_MODULE.name==module).first()

  if mObj:
    obj = db.query(TBL_USER.id, TBL_USER.notification, TBL_MODULE.url).\
          outerjoin(TBL_USER_ROLE, TBL_USER_ROLE.parent_id == TBL_USER.id).\
          outerjoin(TBL_ROLE, TBL_ROLE.id == TBL_USER_ROLE.role_id).\
          outerjoin(TBL_ROLE_MODULE, TBL_ROLE_MODULE.parent_id == TBL_ROLE.id).\
          outerjoin(TBL_MODULE, TBL_MODULE.id == TBL_ROLE_MODULE.module_id).\
          filter(TBL_MODULE.name == module).\
          group_by(TBL_USER.id, TBL_USER.notification, TBL_MODULE.url).\
          all()
    id  = str(uuid.uuid4())
    data_notification = {
            'id': id,
            'module_id': mObj.id,
            'data': message,
            'company_id': getattr(mObj, 'company_id', None),
          }
    ntf = TBL_NOTIFICATION(**data_notification)
    db.add(ntf)

    for u in obj:
      uObj = TBL_USER_NOTIFICATION(**{
          'user_id': u.id,
          'notification_id': id,
          're_created_at': datetime.now()
        })
      db.add(uObj)

      try:
          '''
          Start Push WebSocket Notification
          '''
          data_notification['module_url'] = u.url if u.url else ''
          data_notification['is_seen'] = False
          data_notification['re_created_at'] = datetime.now()
          ws_message = PlayloadMessage(client_id=u.id, content=data_notification)
          asyncio.run(manager.send_personal_message(ws_message.to_dict(), u.id))
          '''
          End Push WebSocket Notification
          '''
      except:
        logger.error(f"[WebSocket] can't push notification to user {u.id}")
      
      '''
      Start Push notification
      '''
      if u.notification:
        print('push notification to user %s'%u.id)
        #http://sforsuresh.in/telegram-bot-message-formatting
        #https://www.shellhacks.com/python-send-message-to-telegram/
        #https://medium.com/codex/using-python-to-send-telegram-messages-in-3-simple-steps-419a8b5e5e2
        TOKEN = "5956232176:AAEGFFLQDInXF8eBSlN3qSELMllJx-LFk50"
        chat_id = "721861960"#bot
        chat_id = "-882584017"#group
        # print(message)
        msg = '<b>%s</b>\n %s'%(message['title'],message['description'])
        url = f"https://api.telegram.org/bot{TOKEN}/sendMessage?chat_id={chat_id}&text={msg}&parse_mode=html"
        # print(requests.get(url).json())

      '''
      End Push notification
      '''      

    db.commit()

def get_url_image(img_path:str='default/logo.png'):
  # default_logo = 'default/logo.png'
  full_path = "%s/static/images/"%(os.getenv("APP_URL"))
  return f"{full_path}{img_path}"

def get_action_button(lang, url, new_id):
    
    return [
          {
              "color": "#FFFFFF",
              "icon": "",
              "text": getLang("save_record", {}, lang),
              "method": "post",
              "url": f"{url}"
          },
          {
              "color": "#FF0000",
              "icon": "",
              "text": getLang("edit", {}, lang),
              "method": "get",
              "url": f"{url}/live/{new_id}"
          },
          {
              "color": "#00FF00",
              "icon": "undo",
              "text": getLang("delete", {}, lang),
              "method": "get",
              "url": f"{url}/deleted/{new_id}"
          }
      ]

def render_pdf_file(results, Header, HeaderDict={}):
  from weasyprint import HTML
  html_content = """
  <!DOCTYPE html>
  <html lang="km">
  <head>
      <meta charset="UTF-8">
      <style>
          @page {
              size: A4 landscape;
              margin: 1cm;
          }
          @font-face {
              font-family: 'KhmerOS';
              src: url('https://united-mart-api.innotechcambodia.com/static/fonts/KhmerOS.ttf') format('truetype');
          }
          body {
              font-family: 'KhmerOS', sans-serif;
              font-size: 12px;
          }
          table {
              width: 100%;
              border-collapse: collapse;
          }
          table, th, td {
              border: 1px solid black;
          }
          th, td {
              padding: 0px 4px;
              text-align: left;
          }
          th {
              background-color: #f2f2f2;
          }
      </style>
  </head>
  <body>
  """
  header = ""
  for col in Header:
    header += "<th>%s</th>"%(col)
    
  data = ''
  for row in results:
    data += "<tr>"
    for col in HeaderDict:
      field = col.get('label') if col.get('label') else col.get('field')
      Value = row[field]
      data += "<td>%s</td>"%(Value)
    data += "</tr>"
    
  table_data = "<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>"%(header,data)
  end_html = "</body></html>"
  html_content = html_content + table_data + end_html
  # Convert HTML to PDF
  pdf_file = HTML(string=html_content).write_pdf()

  # Return the PDF as a StreamingResponse
  return StreamingResponse(BytesIO(pdf_file), media_type="application/pdf", headers={"Content-Disposition": "attachment;filename=data%s.pdf"%(time.strftime('%Y%m%d%H%M%S'))})

def format_value(model, obj, header):
  fields = []
  for f in header:
    if f.get('model') or f.get('label'): 
      if f.get('concat'):
        concat = []
        for c in f.get('concat'):
          if len(concat) > 0:
            concat.append(c.get('separator', ' '))
          else:
            concat.append(c.get('separator', ''))
            
          concat.append(getattr(c.get('model', model), c.get('field')))
        fields.append(func.concat(*concat).label(f.get('label')))
        
      elif f.get('json_agg'):
        aggregate = []
        f1 = f.get('json_agg')[0]
        for c in f.get('json_agg', []):
          aggregate.extend([c.get('field',''),getattr(c.get('model'), c.get('field'))])
          
        fields.append(func.coalesce(func.json_agg(
            func.json_build_object(*aggregate)
          ).filter(getattr(f1.get('model'), f1.get('field')).isnot(None)),
          func.cast([], JSON)).label(f.get('label')))
                
      else:
        fields.append(getattr(f.get('model', model), f.get('field')).label(f.get('label')))
    
    else:
      fields.append(eval(f'model.{f.get("field")}'))
  
    obj = obj.with_entities(*fields)
    
  return obj.all() 

def get_header_cols(header) -> dict:
  list_main_cols = []
  list_header_cols = []
  
  for f in header:
    if (f.get('field') or f.get('label')) and not f.get('hide_in_export', False):
    
      list_header_cols.append(f.get('text'))
      if not f.get('label'):
        list_main_cols.append(f.get('field'))
      else:
        list_main_cols.append(f.get('label'))
  
  return {
    "main_cols": list_main_cols,
    "header_cols": list_header_cols
  }

def prepare_row_table(results, MainColumns, Header):
  Rows = []
  for row in results:
    DataValue = []
    for col in MainColumns:
      if isinstance(row, dict):
          Value = row.get(col)  # Dictionary access
      else:
          Value = getattr(row, col, None)
      DataValue.append(Value)

    Rows.append(DataValue)
    
  df = pd.DataFrame(Rows, columns=Header)
    
  return df

def prepare_data_main_table(results, MainColumns, Header) -> dict:
  df = prepare_row_table(results, MainColumns, Header)
  return {"main_table": df}
  
def prepare_data_sub_table(**kwargs) -> dict:
  dict_results = {}
  
  dict_sub_data = kwargs.get("dict_sub_data", {})
  dict_sub_header = kwargs.get("dict_sub_header", {})
  dict_sub_models = kwargs.get("dict_sub_models", {})
  list_id = kwargs.get('main_id', [])
  record_type = kwargs.get('record_type', '')
  module_list = kwargs.get('moduleList', None)
  
  # Loop through key-value pairs
  for key, value in dict_sub_data.items():
    
    # sub header
    header = dict_sub_header.get(key, [])
    header.append({'field': 're_version', 'text': 'Version'})

    # table name
    sub_model = dict_sub_models.get(key, None)
    model_suffix = {
      'HISTORY' : '_HISTORY',
      'UNAUTH'  : '_UNAUTH',
      'DELETED' : '_DELETED',
      'REJECTED': '_REJECTED',
    }.get(record_type)
    if model_suffix and hasattr(module_list, str(sub_model.__name__) + model_suffix):
      sub_model = getattr(module_list, str(sub_model.__name__) + model_suffix)
    
    
    # format data and join relation table
    value = value.filter(sub_model.parent_id.in_(list_id))
    dict_sub_data = format_value(sub_model, value, header)
    
    # re-convert header
    dict_header = get_header_cols(header)
    
    main_cols = dict_header.get("main_cols", [])
    header_cols = dict_header.get("header_cols", [])
    sub_df = prepare_row_table(dict_sub_data, main_cols, header_cols)
    
    dict_results.update({
      key: sub_df
    })

  return dict_results

def render_excel_file(results, MainColumns, Header, **kwargs):

  main_table = prepare_data_main_table(results, MainColumns, Header)
  sub_table = prepare_data_sub_table(**kwargs)
  print("sub data is done")
  data_frames = {**main_table, **sub_table}
  
  output = BytesIO()
  # Write the Data Frames to the Excel file in memory
  with pd.ExcelWriter(output, engine="openpyxl") as writer:
    for sheet_name, df in data_frames.items():
      df.to_excel(writer, sheet_name=sheet_name, index=False)
      
      # Get the workbook and the sheet
      workbook = writer.book
      sheet = workbook[sheet_name]
      
      sheet.row_dimensions[1].height = 20
      
      # Apply styles to the header row
      header_fill = PatternFill(start_color="D3D3D3", end_color="D3D3D3", fill_type="solid")
      header_font = Font(bold=True, color="000000")
      header_alignment = Alignment(horizontal="center", vertical="center")
      
      for col_num, column_title in enumerate(df.columns, 1):
          cell = sheet.cell(row=1, column=col_num)
          cell.fill = header_fill
          cell.font = header_font
          cell.alignment = header_alignment
        
      for col in sheet.columns:
        
        max_length = 0
        column = col[0].column_letter  # Get the column name
        temp_column_name = ""
        temp_number = 0
        for cell in col:
            try:
                if len(str(cell.value)) > max_length:
                    max_length = len(cell.value)
            except:
                pass
            
            if not temp_column_name:
              temp_column_name = cell.value
            
            if len(str(cell.value)) > temp_number:
              temp_number = len(str(cell.value))
            
        if not temp_number:
          temp_number = max_length
        
        if temp_number > 100:
          temp_number = 98
        
        adjusted_width = (temp_number + 2)  # Add some padding to the column width
        sheet.column_dimensions[column].width = adjusted_width

  # Move the cursor to the beginning of the BytesIO stream
  output.seek(0)
  
  # Return the streaming response
  return StreamingResponse(
    output,
    media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    headers={"Content-Disposition": "attachment;filename=data.xlsx"}
  )
    
  # return StreamingResponse(output, media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet", headers={"Content-Disposition": "attachment;filename=data.xlsx"})

def render_csv_file(results, Header, HeaderDict={}):
  
  # Create a CSV stream
  stream = io.StringIO()
  writer = csv.writer(stream)
  writer.writerow(Header)

  # Write the results to the CSV stream
  for row in results:
    DataValue = []
    for col in HeaderDict:
      field = col.get('label') if col.get('label') else col.get('field')
      Value = row[field]
      DataValue.append(Value)

    writer.writerow(DataValue)

  # Return the CSV stream as a StreamingResponse
  return StreamingResponse(iter([stream.getvalue()]), media_type="text/csv",
                          headers={"Content-Disposition": f"attachment; filename=data.csv"})

async def read_csv_excel_file(file,lang:str='en', self=None):
  
  content = await file.read()
  self.header = self.get_header()
  Header = []
  
  # get header base on Excel file
  fd = pd.read_excel(BytesIO(content), header=0)
  data_fd = fd.columns.tolist()
  
  # Map header from excel file to header in the module header
  for col in data_fd:
      for f in self.header:
        if f.get('field') and not f.get('model') and str(f.get('text')).lower() == str(col).lower():
          Header.append(f.get('field'))
          break
  
  if file.filename.split('.')[-1].lower() == 'csv':
    data = pd.read_csv(StringIO(content.decode("utf-8")), header=None, names=Header, skiprows=1)
  elif file.filename.split('.')[-1].lower() == 'xlsx':
    data = pd.read_excel(BytesIO(content), header=None, names=Header, skiprows=1, engine='openpyxl')
  else:
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                        detail=getLang('invalid_file_format', lang=lang))

  if data.empty:
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,  detail=getLang('invalid_file_format', lang=lang))
    
  return data


async def prepare_main_table_excel_file(content, sheet_name, header, file_type, **kwargs):
  
  # content = await file.read()
  # self.header = self.get_header()
  Header = []
  original_header = []
  
  df_columns = kwargs.get("df_columns", [])
  lang = kwargs.get("lang", [])
  
  # Map header from excel file to header in the module header
  for col in df_columns:
      for f in header:
        
        if f.get('field') and not f.get('model') and str(f.get('text')).lower() == str(col).lower() or f.get('model') and str(f.get('text')).lower() == str(col).lower():
          print("f.get('field')", f.get('field'))
          original_header.append(f.get('field'))
                
        if f.get('field') and not f.get('model') and str(f.get('text')).lower() == str(col).lower():
          Header.append(f.get('field'))
          break
  
  if sheet_name == 'main_table':
    original_header += ['re_created_at']
  
  if file_type == 'csv':
    data = pd.read_csv(StringIO(content.decode("utf-8")), header=None, names=original_header, skiprows=1)
  elif file_type == 'xlsx':

    data = pd.read_excel(BytesIO(content), sheet_name=sheet_name, header=None, names=original_header, skiprows=1, engine='openpyxl', index_col=None)
  else:
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,
                        detail=getLang('invalid_file_format', lang=lang))

  if data.empty:
    raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST,  detail=getLang('invalid_file_format', lang=lang))

  return {
    sheet_name: data[Header]
  }

async def read_multi_sheet_csv_excel_file(file, lang:str='en', self=None, **kwargs):
  
  
  dict_result = {}
  content = await file.read()
  
  # get header base on Excel file
  fd = pd.read_excel(BytesIO(content), sheet_name=None, header=0)
  
  # Extract column headers for each sheet
  columns_dict = {sheet_name: df.columns.tolist() for sheet_name, df in fd.items()}

  file_type = file.filename.split('.')[-1].lower()
  
  # Example: Print the column headers for each sheet
  for sheet_name, columns in columns_dict.items():

      if sheet_name == 'main_table':
        header = self.get_header()
      else:
        header = self.get_header_sub().get(sheet_name, [])
      
      header.append({'field': 're_version', 'text': 'Version'})
        
      kwargs.update({"df_columns": columns, "lang": lang})
      
      data = await prepare_main_table_excel_file(content, sheet_name, header, file_type, **kwargs)
      
      dict_result.update(data)

  return dict_result


def import_multi_data(db, module, model, multi_data, current_user, **kwargs):
  
  
  sub_models = kwargs.get("sub_models", "")
  
  # Import file to selected table
  audit = {
      're_status': 'AUTH',
      're_created_by': current_user.id,
      're_created_at': datetime.now(),
      're_deleted_at': None,
      'system_date':  time.strftime('%Y-%m-%d %H:%M:%S'),
      'branch_id': current_user.token_working_branch_id,
      'company_id': current_user.token_working_company_id
  }
  
  # Loop through key-value pairs
  for key, data in multi_data.items():
    
    if key != 'main_table':
      # table name
      model = sub_models.get(key, None)
      module = ""
    
    # Check column type in the table
    columns = {}
    columnsData = model().__table__.columns # Get all column name of the table
    for column in columnsData:
        columnType = str(column.type.compile(dialect=None)).split("(")[0] # Data type without length
        columns[column.name] = columnType.lower() # Convert data type to lowercase
        
    # Iterative in the csv file element
    listData = []
    overrideColumType = ['datetime', 'json', 'timestamp', 'date']
    
    for index, row in data.iterrows():
        
        dataDict =	{}
        dataDict.update(row.to_dict())
        dataDict.update(audit)
        dataDict.update({'re_version': dataDict.get('re_version', 0)})
        
        # iterative in csv object
        for tableColumn in row.to_dict():
            tableColumnType = columns[tableColumn]  
            if tableColumnType == 'boolean':
                dataDict[tableColumn] = False if str(dataDict[tableColumn]).lower() in ['0', 'false', 'f', 'no'] else True 

              # Update column value to None if condition true
            if tableColumnType in overrideColumType and row[tableColumn] == '' or row[tableColumn] == None or str(row[tableColumn]).lower() == 'nan' or str(row[tableColumn]).lower() == 'nat':
                dataDict[tableColumn] = None
        
        if not 'id' in dataDict or not dataDict['id']:
            dataDict['id'] = get_module_id(module)
            
        listData.append(dataDict)
    
    # Compare column in table with csv
    if listData:
        for key in listData[0].items():
            if not hasattr(model, key[0]):
                raise HTTPException(    
                    status_code=status.HTTP_403_FORBIDDEN,
                    detail={'Not found':[str(model().__class__.__name__) + ' has no attribute ' + key[0]]}
                )
                
    for row in listData:
      dataEntry =	model(**row)
      modelEntry = db.query(model).filter_by(id=str(row['id'])).first()
      if modelEntry:
        for key, value in row.items():
              setattr(modelEntry, key, value)
      else:
        db.add(dataEntry)
  
  db.commit()
  

def import_data(module, model, data, current_user):
  # Import file to selected table
  audit = {
      're_version': 0,
      're_status': 'AUTH',
      're_created_by': current_user.id,
      're_created_at': datetime.now(),
      're_deleted_at': None,
      'system_date':  time.strftime('%Y-%m-%d %H:%M:%S'),
      'branch_id': current_user.working_branch
  }
  # Check column type in the table
  columns = {}
  columnsData = model().__table__.columns # Get all column name of the table
  for column in columnsData:
      columnType = str(column.type.compile(dialect=None)).split("(")[0] # Data type without length
      columns[column.name] = columnType.lower() # Convert data type to lowercase
      
  # Iterative in the csv file element
  listData = []
  overrideColumType = ['datetime', 'json', 'timestamp', 'date']
  
  for index, row in data.iterrows():
      
      dataDict =	{}
      dataDict.update(row.to_dict())
      dataDict.update(audit)
      
      # iterative in csv object
      for tableColumn in row.to_dict():
          tableColumnType = columns[tableColumn]  
          if tableColumnType == 'boolean':
              dataDict[tableColumn] = False if str(dataDict[tableColumn]).lower() in ['0', 'false', 'f', 'no'] else True 

            # Update column value to None if condition true
          if tableColumnType in overrideColumType and row[tableColumn] == '' or row[tableColumn] == None or str(row[tableColumn]).lower() == 'nan' or str(row[tableColumn]).lower() == 'nat':
              dataDict[tableColumn] = None
      
      if not 'id' in dataDict or not dataDict['id']:
          dataDict['id'] = get_module_id(module)
          
      listData.append(dataDict)
  
  # Compare column in table with csv
  if listData:
      for key in listData[0].items():
          if not hasattr(model, key[0]):
              raise HTTPException(    
                  status_code=status.HTTP_403_FORBIDDEN,
                  detail={'Not found':[str(model().__class__.__name__) + ' has no attribute ' + key[0]]}
              )
              
  for row in listData:
    dataEntry =	model(**row)
    modelEntry = db.query(model).filter_by(id=str(row['id'])).first()
    if modelEntry:
      for key, value in row.items():
            setattr(modelEntry, key, value)
    else:
      db.add(dataEntry)
  
  db.commit()

def get_list_sort(model, sort, header=[]):
  field_model = model
  sorts = sort.split(',')
  arr = []
  for s in sorts:
    field, order = s.split(':')
    for h in header:
      if 'label' in h and h.get('label') == field:
        if h.get('model'):
          field_model = h.get('model')
          break
          
        elif h.get('concat'):
          for c in h.get('concat'):
            field_model = c.get('model', model)
            break

    if order == 'asc':
      arr.append(getattr(field_model, field).asc())
    else:
      arr.append(getattr(field_model, field).desc())
    
  return arr

def get_list_search(model, search, header):
  search = json.loads(search)
  arr = []
  for s in search:
    for h in header:
      if 'label' in h and h.get('label') == s.get('field'):
        if h.get('model'):
          field = getattr(h.get('model'), h.get('field'))
          arr.append(cast(field, String).ilike("%{}%".format(s.get('value'))))
          
        elif h.get('concat'):
          for c in h.get('concat'):
            field = getattr(c.get('model', model), c.get('field'))
            arr.append(cast(field, String).ilike("%{}%".format(s.get('value'))))
            
        elif h.get('json_agg'):
          for f in h.get('json_agg'):
            field = getattr(f.get('model', model),f.get('field'))
            arr.append(cast(field, String).ilike("%{}%".format(s.get('value'))))
        break
          
      elif s.get('field') == h.get('field'):
        field = getattr(model,s.get('field'))
        arr.append(cast(field, String).ilike("%{}%".format(s.get('value'))))
        break
           
  return arr

def get_list_filter(model, filter, header):
  arr = []
  for f in filter:
    field = None
    for h in header:
      if 'label' in h and h.get('label') == f.get('field'):
        if h.get('model'):
          field = getattr(h.get('model'), h.get('field'))
          
        elif h.get('concat'):
          fs = []
          for c in h.get('concat'):
            if len(fs) > 0:
              fs.append(c.get('separator', ' '))
            else:
              fs.append(c.get('separator', ''))
            fs.append(getattr(c.get('model', model), c.get('field')))
          field = func.concat(*fs)
            
        elif h.get('json_agg'):
          fs = []
          for j in h.get('json_agg'):
            fs.append(getattr(j.get('model', model), j.get('field')))
          field = func.concat(*fs)
            
        break
          
      elif f.get('field') == h.get('field'):
        field = getattr(model,f['field'])
        break
      
    if field is None:
      field = getattr(model,f['field'])
      
    if f['operation'] == '==':
      arr.append(field==f['value'])
    elif f['operation'] == '!=':
      arr.append(field!=f['value'])
    elif f['operation'] == '>=':
      arr.append(field>=f['value'])
    elif f['operation'] == '<=':
      arr.append(field<=f['value'])
    elif f['operation'] == '>':
      arr.append(field>f['value'])
    elif f['operation'] == '<':
      arr.append(field<f['value'])
    elif f['operation'] == 'like':
      arr.append(cast(field, String).ilike("%{}%".format(f['value'])))
    elif f['operation'] == 'in':
      arr.append(field.in_(f['value'].split(',')))
    elif f['operation'] == 'not_in':
      arr.append(~field.in_(f['value'].split(',')))
    elif f['operation'] == 'not_empty':
      arr.append(field.is_not(None))
      if str(field.type) != 'BOOLEAN':
        arr.append(field!='')
    elif f['operation'] == 'empty':
      if str(field.type) == 'BOOLEAN':
        arr.append(field.is_(None))
      else:
        arr.append(or_(field=='', field.is_(None)))
    elif f['operation'] == 'between':
      arr.append(field.between(f['value'].split(',')[0], f['value'].split(',')[1]))
    elif f['operation'] == 'not_between':
      arr.append(~field.between(f['value'].split(',')[0], f['value'].split(',')[1]))
  
  return arr
        

def get_list_select_field(model, header, module_obj=None, module_permission=[]):
  fields = []
  mask_fields = module_obj.mask_field.split(',') if module_obj and module_obj.mask_field else [] 
  for f in header:
    
    if f.get('model') or f.get('label'): 
      if f.get('label') in mask_fields and not ('VM' in module_permission):
        case_expr = get_case_expr({'case':[{'when':True,'then':'*****'}],'label':f.get('label')})
        fields.append(case_expr) 
        continue

      if f.get('concat'):
        concat = []
        for c in f.get('concat'):
          if len(concat) > 0:
            concat.append(c.get('separator', ' '))
          else:
            concat.append(c.get('separator', ''))
            
          concat.append(getattr(c.get('model', model), c.get('field')))
        fields.append(func.concat(*concat).label(f.get('label')))
        
      elif f.get('json_agg'):
        aggregate = []
        f1 = f.get('json_agg')[0]
        for c in f.get('json_agg', []):
          aggregate.extend([c.get('field',''),getattr(c.get('model'), c.get('field'))])
          
        fields.append(func.coalesce(func.json_agg(
            func.json_build_object(*aggregate)
          ).filter(getattr(f1.get('model'), f1.get('field')).isnot(None)),
          func.cast([], JSON)).label(f.get('label')))

      elif 'func' in f:
        fields.append(f.get('func').label(f.get('label')))
        '''
        func.string_agg(
          func.concat(
              User.first_name,
              ' ',
              User.last_name,
              ' <',
              User.email,
              '>'
          ),
          ', '
        )
        # Alice Smith <alice@test.com>, Bob Brown <bob@test.com>
        '''
      elif f.get('case'):
        case_expr = get_case_expr(f)
        fields.append(case_expr)    

      else:
        fields.append(getattr(f.get('model', model), f.get('field')).label(f.get('label')))
    
    else:
      if f.get('field') in mask_fields and not ('VM' in module_permission):
        case_expr = get_case_expr({'case':[{'when':True,'then':'*****'}],'label':f.get('field')})
        fields.append(case_expr)
      else:
        fields.append(eval(f'model.{f.get("field")}'))

  return fields

def get_case_expr(field):
    whens = []
                
    for condition in field.get('case', []):
        
        when_value = condition.get('when')
        then_value = condition.get('then')
        if isinstance(then_value, list):
            concat = []
            for c in then_value:
                if len(concat) > 0:
                    concat.append(' ')
                
                concat.append(c if isinstance(c, str) else getattr(c[0], c[1]))
                
            then_value = func.concat(*concat)
            
        if when_value is not None and then_value is not None:
            whens.append((when_value, then_value))
    
    # Build the CASE expression properly for PostgreSQL
    return case(
        [
            (when, then) for when, then in whens
        ],
        else_=field.get('else', None)
    ).label(field.get('label', 'case_result'))


def get_pagination(page: int, size: int):
  return {
    "limit": size,
    "offset": (page - 1) * size
  }
  
def render_address(province='', district='', commune='', village='', city='', street='', house_no='', lang='en', label=False):
  # Helper function to safely get a value or return an empty string
  lang = str(lang).lower()
  def get_name(table, id_):
      return db.query(table.name if lang == 'en' else table.name_lc).filter_by(id=id_).scalar() or ''

  label_dict = {  
      "Street"  : {"kh":u"ផ្លូវ", "en":"St."},
      "HouseNo" : {"kh":u"ផ្ទះលេខ", "en":"No."},
      "Village" : {"kh":u"ភូមិ", "en":"Village"},
      "Commune" : {"kh":u"ឃុំ/សង្កាត់", "en":"Commune"},
      "District": {"kh":u"ស្រុក/ខណ្ឌ", "en":"District"},
      "Province": {"kh":u"ខេត្ត/ក្រុង", "en":"Province"},
    }
    
  if province in ['112', '12']:
    label_dict.update({"Province": {"kh": u"ក្រុង", "en": "City"}})
  else:
    label_dict.update({"Province":{"kh":u"ខេត្ត/ក្រុង", "en":"Province"}})
      
  province = get_name(TBL_PROVINCE, province) if province else ''
  district = get_name(TBL_DISTRICT, district) if district else ''
  commune  = get_name(TBL_COMMUNE, commune) if commune else ''
  village  = get_name(TBL_VILLAGE, village) if village else ''

  # Handle None values for other fields
  house_no = house_no or ''
  street   = street or ''
  city     = city or ''
    
  if label:
      if lang:
        if lang == 'kh':
          house_no = f"{label_dict.get('HouseNo',{}).get(lang,'')}  {house_no}" if house_no else ''
          street   = f"{label_dict.get('Street',{}).get(lang,'')}  {street}" if street else ''
          village  = f"{label_dict.get('Village',{}).get(lang,'')}  {village}" if village else ''
          commune  = f"{label_dict.get('Commune',{}).get(lang,'')}  {commune}" if commune else ''
          district = f"{label_dict.get('District',{}).get(lang,'')} {district}" if district else ''
          province = f"{label_dict.get('Province',{}).get(lang,'')}  {province}" if province else ''
        else:
          house_no = f"{label_dict.get('HouseNo',{}).get(lang,'')}  {house_no}" if house_no else ''
          street   = f"{label_dict.get('Street',{}).get(lang,'')}  {street}" if street else ''
          village  = f"{village}  {label_dict.get('Village',{}).get(lang,'')}" if village else ''
          commune  = f"{commune}  {label_dict.get('Commune',{}).get(lang,'')}" if commune else ''
          district = f"{district}  {label_dict.get('District',{}).get(lang,'')}" if district else ''
          province = f"{province}  {label_dict.get('Province',{}).get(lang,'')}" if province else ''

  list_address = [house_no, street, village, commune, district, province, city]

  list_address = [_f for _f in list_address if _f]
  address = ", ".join(list_address)

  return address

def get_accessible_modules(user) -> List[dict]:
  """
  Retrieves a list of accessible modules for a given user.

  This function queries the database to find all distinct modules that a user has access to,
  based on their roles and associated permissions.

  Args:
    user (User): The user object for whom to retrieve accessible modules.

  Returns:
    List[dict]: A list of dictionaries where each dictionary contains the module ID and module model.
  """
  modules = db.query(TBL_MODULE.id, TBL_MODULE.model, TBL_MODULE.url). \
    join(TBL_ROLE_MODULE, TBL_ROLE_MODULE.module_id == TBL_MODULE.id).\
    join(TBL_ROLE, TBL_ROLE.id == TBL_ROLE_MODULE.parent_id). \
    join(TBL_USER_ROLE, TBL_USER_ROLE.role_id == TBL_ROLE.id). \
    filter(TBL_USER_ROLE.parent_id == user.id).distinct(). \
    filter(TBL_MODULE.model.isnot(None), TBL_MODULE.model != ''). \
    filter(TBL_USER_ROLE.branch_id == user.working_branch). \
    all()
  
  return jsonable_encoder(modules)

def set_user_activity_log(db, user, module: str, action: str, log_info: str, direct_commit: bool = True):
  """
  Logs user activity by creating a new UserActivityLog entry in the database.

  Args:
    user_id (str): The ID of the user performing the activity.
    module (str): The module where the activity took place.
    action (str): The action performed by the user.
    log_info (str): Additional information about the activity.

  Returns:
    None
  """
  module_obj = db.query(TBL_MODULE).filter(TBL_MODULE.name == module).first()
  if module_obj and module_obj.enable_log == True:
    if 'ALL' in module_obj.log_action.split() or action in module_obj.log_action.split():
      log_entry = TBL_USER_ACTIVITY_LOG(
        user_id       = user.id,
        module        = module,
        action        = action,
        log_info      = log_info,
        ip_address    = user.ip_address,
        user_agent    = user.user_agent,
        company_id    = user.token_working_company_id,
        branch_id     = user.token_working_branch_id,
        re_created_at = datetime.now()
      )
      db.add(log_entry)
      if direct_commit:
        db.commit()
      