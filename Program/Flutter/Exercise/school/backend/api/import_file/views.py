import json
import time
from main import app
from core.crud_api import *
from .models import *
from core.security import *
from pathlib import Path
from fastapi import HTTPException, status
import core.lib as core_lib
import uuid
from datetime import datetime
import csv
import pandas as pd

class ImportType(Enum):
    add = 'add'
    override = 'override'
    clear = 'clear'
    
# Custom route for import file
@app.post("/api/v1/wb/import-file", tags=['Import File'])
async def import_file(
    table_name  : Annotated[str, Form()],
    type        : Annotated[ImportType, Form()],
    note        : str | None = Form(None),
    file        : UploadFile = File(...),
    current_user: User         = Depends(get_current_active_user),
    db          : Session      = Depends(get_db)
):
    try:
        
        # User permission
        if not core_lib.check_role_permission(db, current_user, 'ImportFile', 'C'):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN, 
                detail=core_lib.getLang('permission_denied', lang=current_user.language)
            )
        type = type.value
        allow_extension = ['csv', 'xlsx']
        file_extension = Path(file.filename).suffix.lower()[1:]
        
        if file_extension not in allow_extension:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Invalid file extension. Only image files (csv, xlsx) are allowed."
            )
            
        # Input empty table name
        if not table_name:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Table name is required"
            )
            
        # Input empty import type
        if not type:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Import Type is required"
            )
            
        # Create new record in table file_import
        id = str(uuid.uuid4())
        importFile = TBL_IMPORT_FILE(
            id            = id,
            table_name    = table_name,
            type          = type,
            note          = note,
            re_status     = 'AUTH',
            re_created_by = current_user.id,
            re_created_at = datetime.now(),
            system_date    = time.strftime('%Y-%m-%d %H:%M:%S'),
            branch_id     = current_user.token_working_branch_id,
            company_id    = current_user.token_working_company_id,
        )

        db.add(importFile)
        db.commit()
        importFile = db.query(TBL_IMPORT_FILE).filter(TBL_IMPORT_FILE.id == id).first()
        
        # Import file to selected table
        audit = {
            're_version'   : 0,
            're_status'    : 'AUTH',
            're_created_by': current_user.id,
            're_created_at': datetime.now(),
            're_updated_by': current_user.id,
            're_updated_at': datetime.now(),
            're_deleted_at': None,
            'system_date'   : time.strftime('%Y-%m-%d %H:%M:%S'),
            'branch_id'    : current_user.token_working_branch_id,
            'company_id'   : current_user.token_working_company_id,
        }
        moduleObj        = __import__("main") # Get the all module
        tableObj         = getattr(moduleObj, table_name.upper()) # Get table object
        contents         = await file.read()  # Read the contents of the uploaded file
    
        # Check column type in the table
        columns = {}

        columnsData = tableObj().__table__.columns # Get all column name of the table
        for column in columnsData:
            columnType = str(column.type.compile(dialect=None)).split("(")[0] # Data type without length
            columns[column.name] = columnType.lower() # Convert data type to lowercase
            
        # Parse the CSV data
        if file_extension == 'csv': 
            decoded_contents = contents.decode(encoding='utf-8-sig')  # Decode the contents from bytes to string
            csv_data = csv.DictReader(decoded_contents.splitlines())
        elif file_extension == 'xlsx': 
            df = pd.read_excel(io.BytesIO(contents))
            df.fillna('', inplace=True)
            csv_data = df.to_dict(orient='records')

        # Iterative in the csv file element
        listData = []
        overrideColumType = ['datetime', 'json', 'timestamp', 'date']
        for row in csv_data:
            dataDict = {}
            dataDict.update(dict(row))
            
            if 're_version' in row and row['re_version']:
                audit['re_version'] = row['re_version']
                dataDict.pop('re_version', None)
                
            if 'branch_id' in row and row['branch_id']:
                audit['branch_id'] = row['branch_id']
                dataDict.pop('branch_id', None)
            
            dataDict.update(audit)
            listData.append(dataDict)
            
            # iterative in csv object
            for tableColumn in row:
                tableColumnType = columns[tableColumn]  
                if tableColumnType == 'boolean':
                    dataDict[tableColumn] = False if str(dataDict[tableColumn]).lower() in ['0', 'false', 'f', 'no'] else True 
                
                if tableColumnType == 'time':
                    dataDict[tableColumn] = None if dataDict[tableColumn] == '' else dataDict[tableColumn]

                # Update column value to None if condition true
                if tableColumnType in overrideColumType and row[tableColumn] == '' or row[tableColumn] == None or str(row[tableColumn]).lower() == 'nan' or str(row[tableColumn]).lower() == 'nat':
                    dataDict[tableColumn] = None
                    
                if tableColumnType == 'json':
                    value = row[tableColumn]
                    # Check if the value is string and not empty
                    if isinstance(value, str) and value.strip() != '': 
                        try:
                            dataDict[tableColumn] = json.loads(value)
                        except json.JSONDecodeError:
                            # Try to safely fix common mistakes like single quotes
                            try:
                                fixed_value = (
                                    value.replace("'", '"')  
                                    .replace("None", "null") 
                                    .replace("True", "true")
                                    .replace("False", "false")
                                )
                                dataDict[tableColumn] = json.loads(fixed_value)
                            except Exception:
                                dataDict[tableColumn] = None
                    else: 
                        dataDict[tableColumn] = None
                elif tableColumnType == 'json' and row[tableColumn] == '':
                    dataDict[tableColumn] = None
       
        # Compare column in table with csv
        if listData:
            for key in listData[0].items():
                if not hasattr(tableObj, key[0]):
                    raise HTTPException(    
                        status_code=status.HTTP_403_FORBIDDEN,
                        detail={'Not found':[str(tableObj().__class__.__name__) + ' has no attribute ' + key[0]]}
                    )
                  
        # Check import type to execute import script               
        sqlScript = ''
        
        if type =='clear': # Option 'clear'
            sqlScript = 'DELETE FROM "%s" ;'%table_name
        
        elif type == 'override': # Option 'override'
            for delete in listData:
                currentId  = delete.get('id','')
                sqlScript += ''' DELETE FROM "%s" WHERE "id" = '%s' ; '''%(table_name, currentId)
        if sqlScript:
            db.execute(sqlScript)
            db.commit()
        for row in listData:
            dataEntry 	=	tableObj(**row)
            db.add(dataEntry)
            db.commit()
            
        # Return record with success message
        return {
            'message': "Record was import successfully"
        }
        
    except Exception as e:
        # raise e
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred during import: " + str(e)
        )
    finally:
        db.close()