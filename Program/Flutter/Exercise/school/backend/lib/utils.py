from enum import Enum
import json, math
import core.lib as core_lib
from sqlalchemy import func, or_, and_
from fastapi.encoders import jsonable_encoder
from sqlalchemy.dialects.postgresql import JSON
from core.db import db
from .sync import sync_to_central

class UserType(Enum):
    BUYER = 'buyer'
    SELLER = 'seller'
    
class RoleType(Enum):
    BANK = 'bank'
    BUSINESS = 'business'

class FactoringType(Enum):
    BUYER_LED = 'buyer-led'
    SELLER_LED = 'seller-led'

def post_sync_data(tables_with_filters: list[tuple[object, list]], module: str = "custom"):
    sync_entries = []
    total_records = 0
    table_ids_map = {}

    for table, filters in tables_with_filters:
        rows = db.query(table).filter(*filters).all()
        table_name = table.__table__.name.lower()
        row_data = jsonable_encoder(rows)
        sync_entries.append({
            "table_name": table_name,
            "data": row_data
        })
        ids = [row_id for row in rows if (row_id := getattr(row, "id", None)) is not None]
        table_ids_map[table_name] = ids
        total_records += len(rows)

    sync_to_central(
        "/api/v1/sync-data/",
        {"tables": sync_entries},
        module=module,
        tables=table_ids_map,
        record_count=total_records
    )

    return {"status": "queued", "entities": table_ids_map}


def get_valid_supplier_by_user(user:object, supplier:str)->str:
    supplier_id = supplier or user.buyer_seller_id
    # Check if buyer
    role_type = user.role_type
    if role_type == 'buyer':
        supplier_id = db.query(TBL_CUSTOMER_DEPOT_SETTING.supplier_id).filter(
            TBL_CUSTOMER_DEPOT_SETTING.customer_id == supplier_id
        ).limit(1).scalar()
    return supplier_id

def translate_to_khmer(text):
    # Mapping English letters to Khmer pronunciation
    khmer_map = {
        'A': 'អេ', 'B': 'ប៊ី', 'C': 'ស៊ី', 'D': 'ឌី', 'E': 'អ៊ី',
        'F': 'អេហ្វ', 'G': 'ជី', 'H': 'អេច', 'I': 'អាយ', 'J': 'ជេ',
        'K': 'ខេ', 'L': 'អែល', 'M': 'អឹម', 'N': 'អិន', 'O': 'អូ',
        'P': 'ភី', 'Q': 'គ្យូ', 'R': 'អារ', 'S': 'អេស', 'T': 'ធី',
        'U': 'យូ', 'V': 'វី', 'W': 'ដប៊លយូ', 'X': 'អិច', 'Y': 'វៃ',
        'Z': 'ហ្សែ', '-': '-', ' ': ' '
    }
    
    # Mapping English numbers to Khmer numbers
    khmer_numbers = {
        '0': '០', '1': '១', '2': '២', '3': '៣', '4': '៤',
        '5': '៥', '6': '៦', '7': '៧', '8': '៨', '9': '៩'
    }
    
    # Translating characters and numbers
    translated_text = "".join(khmer_map.get(char, khmer_numbers.get(char, char)) for char in text.upper())
    
    return translated_text

def customFilter(
    obj          : None,
    header       : None,
    model        : None,
    field_summary: None,
    module_name  : str = '',
    filter       : str = '',
    sort         : str = '',
    search       : str = '',
    page         : int = 1,
    size         : int = 10,
    full_summary : bool = False,
    distinct     = None,
    summary_alias = None
):
    if search:
        arr = core_lib.get_list_search(model, search, header)
        if arr:
            obj = obj.filter(or_(*arr))
    
    if filter:
        filters = json.loads(filter)
        arr = core_lib.get_list_filter(model, filters, header)
        if arr:
            obj = obj.filter(*arr)

    if sort:
        arr = core_lib.get_list_sort(model, sort, header)
        if arr:
            obj = obj.order_by(*arr)
    else:
        obj = obj.order_by(model.re_updated_at.desc(),model.id)

    fields = build_query_fields(header, model)
    if distinct:
        obj = obj.distinct(*distinct)
    # Summary records fields
    summary = {}
    # Check for summary after join
    if not full_summary:
        result = obj.all()
    else:
        result = obj.with_entities(*fields).all()

    """Add summary amount base on fields"""
    if field_summary:
        summary = {}
        current_alias_map = summary_alias if isinstance(summary_alias, dict) else {}
        fields_to_summarize = field_summary.get("sum", []) + field_summary.get("count", [])

        for field in fields_to_summarize:
            output_key = current_alias_map.get(field, field)
            attribute_name = field

            valid_values = [
                getattr(item, attribute_name)
                for item in result
                if getattr(item, attribute_name, None) is not None
            ]
            
            if field in field_summary.get("sum", []):
                value = sum(valid_values)
            else:
                value = len(set(valid_values))
                
            summary[output_key] = value

    page = int(page) - 1
    data = obj.limit(int(size)).offset(int(page) * int(size))

    data   = data.with_entities(*fields).all()
    total  = obj.count()
    t_page = math.ceil(total / size)

    return {
        "ok"     : True,
        "status" : 200,
        "title"  : module_name,
        "message": "Data was retrieved successfully",
        "error"  : {},
        "data"   : {
            "lists": jsonable_encoder(data),
            "summary"  : summary,
            "meta_data": {
                'total'       : total,
                'total_page'  : t_page,
                'current_page': page + 1,
                'size'        : size,
            },
        }
    }

def build_query_fields_loggedin_user(header, default_model):
    fields = []
    for f in header:
        if f.get('custom'):
            continue  # handled elsewhere
        model = f.get('model', default_model)
        fields.append(getattr(model, f['field']).label(f['label']))
    return fields

def customFilterLoggedinUser(
    obj,
    header,
    model,
    field_summary=None,
    module_name='',
    filter='',
    sort='',
    search='',
    page=1,
    size=10,
    full_summary=False
):
    if search:
        arr = core_lib.get_list_search(model, search, header)
        if arr:
            obj = obj.filter(or_(*arr))
    
    if filter:
        filters = json.loads(filter)
        arr = core_lib.get_list_filter(model, filters, header)
        if arr:
            obj = obj.filter(*arr)

    if sort:
        arr = core_lib.get_list_sort(model, sort)
        if arr:
            obj = obj.order_by(*arr)
    else:
        obj = obj.order_by(model.re_updated_at.desc(), model.id)

    fields = build_query_fields_loggedin_user(header, model)

    # Summary records fields
    summary = {}
    if not full_summary:
        result = obj.all()
    else:
        result = obj.with_entities(*fields).all()

    if field_summary:
        summary = {
            field: (
                sum(getattr(item, field, 0) for item in result if getattr(item, field, None) is not None)
                if field in field_summary.get("sum", [])
                else len(set(getattr(item, field, None) for item in result if getattr(item, field, None) is not None))
            )
            for fields in field_summary.values()
            for field in fields
        }

    # Pagination
    page = int(page) - 1
    size = int(size)

    # Get paginated data
    total = obj.count()
    t_page = math.ceil(total / size)
    data = obj.limit(size).offset(page * size).all()

    # Build flat dicts for each row
    lists = []
    for row in data:
        item = {}
        for idx, col in enumerate(header):
            key = col["label"]
            item[key] = row[idx] if idx < len(row) else None
        lists.append(item)
    seen_ids = set()
    unique_lists = []
    for item in lists:
        if item['id'] not in seen_ids:
            seen_ids.add(item['id'])
            unique_lists.append(item)
    # Now return unique_lists instead of lists

    return {
        "ok": True,
        "status": 200,
        "title": module_name,
        "message": "Data was retrieved successfully",
        "error": {},
        "data": {
            "lists": lists,
            "summary": {},  # Add summary logic if you want
            "meta_data": {
                'total': total,
                'total_page': t_page,
                'current_page': page + 1,
                'size': size,
            },
        }
    }

def build_query_fields(header, model):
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
                    field_col = getattr(c.get('model', model), c.get('field'))
                    field_col = func.coalesce(field_col, '')
                    concat.append(field_col)
                    
                fields.append(func.concat(*concat).label(f.get('label')))
            
            elif f.get('func.json_agg'):
                aggregate = []
                f1 = f.get('func.json_agg')[0]
                for c in f.get('func.json_agg', []):
                    aggregate.extend([c.get('field',''),getattr(c.get('model'), c.get('field'))])
                    
                    fields.append(func.coalesce(func.json_agg(
                        func.json_build_object(*aggregate)
                    ).filter(getattr(f1.get('model'), f1.get('field')).isnot(None)),
                    func.cast([], JSON)).label(f.get('label')))
            
            elif f.get('case'):
                case_expr = get_case_expr(f, model)
                fields.append(case_expr)
                        
            else:
                fields.append(getattr(f.get('model', model), f.get('field')).label(f.get('label')))
        
        else:
            fields.append(eval(f'model.{f.get("field")}'))
            
    return fields

def get_case_expr(field, model):
    whens = []
                
    for condition in field.get('case', []):
        # Get the model (default to main model if not specified)
        condition_model = condition.get('model', model)
        if condition_model is None:
            raise ValueError("Model not specified in case condition")
            
        # Get the column/field
        field_name = condition.get('field')
        if not field_name:
            raise ValueError("Field name not specified in case condition")
            
        column = getattr(condition_model, field_name)
        when_value = condition.get('when')
        then_value = condition.get('then')
        if isinstance(then_value, list):
            concat = []
            for c in then_value:
                if len(concat) > 0:
                    concat.append(' ')
                
                concat.append(getattr(c[0], c[1]))

            then_value = func.concat(*concat)
            
        
        op = condition.get('op', '==')  # default to equality comparison

        if op == '==':
            condition_expr = (column == when_value)
        elif op == '!=':
            condition_expr = (column != when_value)
        elif op == '>':
            condition_expr = (column > when_value)
        elif op == '<':
            condition_expr = (column < when_value)
        elif op == 'in':
            condition_expr = column.in_(when_value)
        elif op == 'custom':
            condition_expr = when_value
        else:
            raise ValueError(f"Unsupported operator: {op}")
        # Create the condition expression
        if condition_expr is not None and then_value is not None:
            whens.append((condition_expr, then_value))
    
    # Build the CASE expression properly for PostgreSQL
    from sqlalchemy import case
    return case(
        [
            (when, then) for when, then in whens
        ],
        else_=field.get('else', None)
    ).label(field.get('label', 'case_result'))


def with_company_condition(base_condition, company_col='member_company_id'):
    """
    More robust version that handles common cases automatically
    """
    try:
        left = base_condition.left
        right = base_condition.right
        
        # Get the actual columns (handles both direct columns and column properties)
        left_col = left if hasattr(left, 'table') else left.property.columns[0]
        right_col = right if hasattr(right, 'table') else right.property.columns[0]
        
        left_table = left_col.table
        right_table = right_col.table
        
        # Handle model classes
        if hasattr(left_table, '__table__'):
            left_table = left_table.__table__
        if hasattr(right_table, '__table__'):
            right_table = right_table.__table__
        
        return and_(
            base_condition,
            left_table.c[company_col] == right_table.c[company_col]
        )
    except Exception as e:
        raise ValueError(f"Could not create company condition: {str(e)}") from e

def build_query_fields_with_custom(header, model):
    fields = []
    for f in header:
        if f.get('custom'):
            continue  # Skip custom fields, handled in query
        if f.get('model') or f.get('label'): 
            if f.get('concat'):
                concat = []
                for c in f.get('concat'):
                    if len(concat) > 0:
                        concat.append(c.get('separator', ' '))
                    else:
                        concat.append(c.get('separator', ''))
                    
                    field = getattr(c.get('model', model), c.get('field'))
                    if c.get('func') == 'split_part':
                        args = c.get('args', ['', 1])  # default args if not provided
                        concat.append(func.split_part(field, args[0], args[1]))
                    else:
                        concat.append(field)
                fields.append(func.concat(*concat).label(f.get('label')))
            elif f.get('func.json_agg'):
                aggregate = []
                f1 = f.get('func.json_agg')[0]
                for c in f.get('func.json_agg', []):
                    aggregate.extend([c.get('field',''),getattr(c.get('model'), c.get('field'))])
                fields.append(func.coalesce(func.json_agg(
                    func.json_build_object(*aggregate)
                ).filter(getattr(f1.get('model'), f1.get('field')).isnot(None)),
                func.cast([], JSON)).label(f.get('label')))
            elif f.get('case'):
                case_expr = get_case_expr(f, model)
                fields.append(case_expr)
            else:
                fields.append(getattr(f.get('model', model), f.get('field')).label(f.get('label')))
        else:
            fields.append(eval(f'model.{f.get("field")}'))
    return fields

def customFilterWithCustomFields(
    obj,
    header,
    model,
    field_summary=None,
    module_name='',
    filter='',
    sort='',
    search='',
    page=1,
    size=10,
    full_summary=False
):
    if search:
        arr = core_lib.get_list_search(model, search, header)
        if arr:
            obj = obj.filter(or_(*arr))
    
    if filter:
        filters = json.loads(filter)
        arr = core_lib.get_list_filter(model, filters, header)
        if arr:
            obj = obj.filter(*arr)

    if sort:
        arr = core_lib.get_list_sort(model, sort)
        if arr:
            obj = obj.order_by(*arr)
    else:
        obj = obj.order_by(model.re_updated_at.desc(), model.id)

    fields = build_query_fields_with_custom(header, model)

    # Summary records fields
    summary = {}
    if not full_summary:
        result = obj.all()
    else:
        result = obj.with_entities(*fields).all()

    if field_summary:
        summary = {
            field: (
                sum(getattr(item, field, 0) for item in result if getattr(item, field, None) is not None)
                if field in field_summary.get("sum", [])
                else len(set(getattr(item, field, None) for item in result if getattr(item, field, None) is not None))
            )
            for fields in field_summary.values()
            for field in fields
        }

    page = int(page) - 1
    data = obj.limit(int(size)).offset(int(page) * int(size))
    data = data.with_entities(*fields).all()
    total = obj.count()
    t_page = math.ceil(total / size)

    # Handle custom fields in the result serialization
    custom_fields = [f['field'] for f in header if f.get('custom')]
    lists = []
    for row in data:
        if custom_fields and isinstance(row, tuple):
            model_obj = row[0]
            item = model_obj.__dict__.copy()
            for idx, field in enumerate(custom_fields):
                item[field] = row[idx + 1]
            item.pop('_sa_instance_state', None)
            lists.append(item)
        else:
            item = row.__dict__.copy() if hasattr(row, '__dict__') else dict(row)
            item.pop('_sa_instance_state', None)
            lists.append(item)

    return {
        "ok": True,
        "status": 200,
        "title": module_name,
        "message": "Data was retrieved successfully",
        "error": {},
        "data": {
            "lists": lists,
            "summary": summary,
            "meta_data": {
                'total': total,
                'total_page': t_page,
                'current_page': page + 1,
                'size': size,
            },
        }
    }