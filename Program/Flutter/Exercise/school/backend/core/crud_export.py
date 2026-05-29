from fastapi import HTTPException, status
import core.lib as core_lib
___ = core_lib.getLang
from fastapi.encoders import jsonable_encoder

class CRUD_EXPORT():
    def before_export(self, data): return data
    def export_file(self, page, size, current_user: dict, record_type: str = 'AUTH', export_type: str = 'CSV', ids: str = '', column: str = '', lang: str = '', filters=None, sort=None, search=None, sub_item=None):
      lang = lang if lang else current_user.language
      self.lang = lang
      mps = core_lib.check_role_permission(self.db, current_user, self.module, 'EP')
      self.mps = mps[1]
      if not mps[0]:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=core_lib.getLang('permission_denied', lang=lang))

      core_lib.set_user_activity_log(self.db, current_user, self.module, 'EP', {})
      self.header = self.get_header()
      self.footer = self.get_footer()
      Header      = []
      MainColumns = []
      
      columns = column.split(',') if column else []
      
      obj, data = self.get_list_data(page, size, current_user, record_type, columns, lang, filters, sort, search, sub_item='', ids=ids)
      list_id = [ o.id for o in obj.all()]
      data = self.before_export(jsonable_encoder(data))
      header_dict = self.get_header()
      
      if record_type == 'HISTORY':
        header_dict.append({'field': 're_version', 'text': 'Version'})

      if columns:
        Header = columns
      else:
        for f in header_dict:
          if (f.get('field') or f.get('label')) and not f.get('hide_in_export', False):
          
            Header.append(f.get('text'))
            if not f.get('label'):
              MainColumns.append(f.get('field'))
            else:
              MainColumns.append(f.get('label'))
      
      sub_models = self.sub_models

      # Initialize sub_data and sub_header only if sub_models exist
      sub_data = self.get_vsi_query(f"_{record_type}" if record_type != 'AUTH' else '') if sub_models else {}
      sub_header = self.get_header_sub() if sub_models else {}

      # Build the kwargs dictionary
      kwargs = {
        "main_id"        : list_id,
        "dict_sub_data"  : sub_data,
        "dict_sub_header": sub_header,
        "dict_sub_models": sub_models or {},
        "record_type"    : record_type,
        "moduleList"     : self.moduleList,
      }

      if export_type == 'CSV':
        return core_lib.render_csv_file(data, Header, header_dict)
      
      elif export_type == 'EXCEL':
        return core_lib.render_excel_file(data, MainColumns, Header, **kwargs)  
      
      elif export_type == 'PDF':
        return core_lib.render_pdf_file(data, Header, header_dict)