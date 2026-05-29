from api.export_file.schemas import ExportSchema
from main import app
from core.crud_api import *
from .models import *
from core.security import *
from fastapi import HTTPException, status
import core.lib as core_lib
from fastapi.responses import StreamingResponse
from datetime import datetime
import csv
import io
from lib.render_api import render_detail
import pandas as pd
from openpyxl.styles import Font
from api.app_translation.models import TBL_APP_TRANSLATION

class TableType(str, Enum):
    auth='auth'
    unauth='unauth'
    history='history'
    deleted='deleted'
    rejected='rejected'
    
# Custom route for import file
@app.post("/api/v1/wb/export-file", tags=['Export File'])
async def export_file(
    data        : ExportSchema,
    current_user: User    = Depends(get_current_active_user),
    db          : Session = Depends(get_db)
):
    try:
        data = data.dict()
        table_name : str = data['table_name']
        file_type  : str = data['file_type'].lower()
        note       : str = data['note']
        # User permission
        if not core_lib.check_role_permission(db, current_user, 'ImportFile', 'EP'):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=core_lib.getLang(
                    'permission_denied', lang=current_user.language)
            )

        # Input empty table name
        if not table_name:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Table name is required"
            )
            
        # Create new record in table file_export
        exportFile = TBL_EXPORT_FILE(
            id            = str(uuid.uuid4()),
            table_name    = table_name,
            note          = note,
            re_status     = 'AUTH',
            re_created_by = current_user.id,
            re_created_at = datetime.now(),
            system_date    = time.strftime('%Y-%m-%d %H:%M:%S'),
            branch_id     = current_user.token_working_branch_id,
            company_id    = current_user.token_working_company_id,
        )

        db.add(exportFile)
        db.commit()
        
        # Auditable columns
        audit = [
            're_status',
            're_created_by',
            're_created_at',
            're_deleted_at',
            're_deleted_by',
            'system_date',
            'comment',
            'authorization',
            # 'branch_id',
            # 'company_id',
            're_is_public',
            're_updated_by',
            're_updated_at',
        ]

        # Get the all module
        moduleObj = __import__("main")

        # Define file name
        now = datetime.now()
        filename = f"{table_name[4:]}_{now.strftime('%Y%m%d%H%M%S')}.{file_type}"
        
        if hasattr(moduleObj, table_name.upper()):
            # Get table object
            tableObj = getattr(moduleObj, table_name.upper())
            queryObj = db.query(tableObj).all()

            # Memory streaming with string data
            file = io.StringIO() if file_type == 'csv' else io.BytesIO()
            
            if file_type == 'xlsx': 
                data = []

                for u in queryObj: 
                    row = {k: v for k, v in u.__dict__.items() if (k != '_sa_instance_state' and k not in audit) or k == 'branch_id'}
                    data.append(row)

                df = pd.DataFrame(data)
                df.fillna("", inplace=True)
                
                with pd.ExcelWriter(file, engine='openpyxl') as writer: 
                    df.to_excel(writer, index=False, sheet_name=table_name[4:])
                    workbook = writer.book
                    worksheet = writer.sheets[table_name[4:]]

                    for cell in worksheet[1]: 
                        cell.font = Font(bold=False)
                file.seek(0)

                return StreamingResponse(
                    file, 
                    media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                    headers={"Content-Disposition": f"attachment; filename={filename}"}
                    )

            else: 
                # Create a BytesIO stream
                file = io.BytesIO()
                text_wrapper = io.TextIOWrapper(file, encoding='utf-8', newline='')

                writer = csv.writer(text_wrapper)

                if queryObj:
                    # Write header
                    header = [c.name for c in queryObj[0].__table__.columns if (c.name not in audit) or c.name == "branch_id"]
                    writer.writerow(header)

                    # Write data rows
                    for row in queryObj:
                        writer.writerow([getattr(row, col) for col in header])
                else:
                    # Empty table
                    header = [c.name for c in tableObj.__table__.columns if (c.name not in audit) or c.name == "branch_id"]
                    writer.writerow(header)

                # Flush the TextIOWrapper to push text into BytesIO
                text_wrapper.flush()
                file = text_wrapper.detach()
                file.seek(0)

                return StreamingResponse(
                    file,
                    media_type="text/csv",
                    headers={
                        "Content-Disposition": f'attachment; filename="{filename}"'
                    }
                )

                
        else:
            # Return message record not found
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail={'Not found': ['Not record found.']}
            )
    except Exception as e:
        logger.error(e)
        raise e
        # raise HTTPException(
        #     status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        #     detail="An error occurred during export: " + str(e)
        # )
    finally:
        db.close()

@app.post("/api/v1/wb/export-translation-excel", tags=['Export File'])
async def export_translation_excel(
    current_user: User = Depends(get_current_active_user),
    db          : Session = Depends(get_db)
):
    try:
        # Permission check
        if not core_lib.check_role_permission(db, current_user, 'ImportFile', 'EP'):
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=core_lib.getLang(
                    'permission_denied', lang=current_user.language)
            )

        # Query & pivot translation
        result = (
            db.query(
                TBL_APP_TRANSLATION.key.label("key"),
                func.max(
                    case((TBL_APP_TRANSLATION.lang == 'en',
                          TBL_APP_TRANSLATION.label))
                ).label("english"),
                func.max(
                    case((TBL_APP_TRANSLATION.lang == 'kh',
                          TBL_APP_TRANSLATION.label))
                ).label("khmer"),
            )
            .group_by(TBL_APP_TRANSLATION.key)
            .order_by(TBL_APP_TRANSLATION.key)
            .all()
        )

        # Convert to DataFrame
        data = [
            {
                "key": r.key,
                "english": r.english or "",
                "khmer": r.khmer or ""
            }
            for r in result
        ]

        df = pd.DataFrame(data)

        # Create Excel in memory
        file = io.BytesIO()
        with pd.ExcelWriter(file, engine="openpyxl") as writer:
            df.to_excel(writer, index=False, sheet_name="translation")

            worksheet = writer.sheets["translation"]
            for cell in worksheet[1]:
                cell.font = Font(bold=True)

        file.seek(0)

        filename = f"app_translation_{datetime.now().strftime('%Y%m%d%H%M%S')}.xlsx"

        return StreamingResponse(
            file,
            media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
            headers={"Content-Disposition": f'attachment; filename="{filename}"'}
        )

    except Exception as e:
        logger.error(e)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )
    finally:
        db.close()

        
@app.get("/api/v1/wb/table-list", tags=['Table List'])
async def table_list(current_user: User = Depends(get_current_active_user), table_type: TableType = TableType.auth):
    # All table from database
    listTableName = db.execute("SELECT table_name FROM information_schema.tables WHERE table_schema='public'")
    tableNames = []
     
    for row in listTableName:
        tableName = row.table_name
        if table_type == 'auth':
            if not ('_unauth' in tableName or '_history' in tableName or '_deleted' in tableName or '_rejected' in tableName):
                tableNames.append(tableName)
        elif tableName.endswith('_{0}'.format(table_type.value)):
            tableNames.append(tableName)
        
        # Take only authorize and unauthorized tables
        # if not 'delete' in tableName and not 'rejected' in tableName and not 'history' in tableName:
        #     tableNames.append(tableName)

    return_data = dict(
        status       = True,
        title        = 'List Table',
        message      = 'List of Table',
        module       = 'lists',
        data         = tableNames,
        total_record = len(tableNames),
        page         = 1,
        size         = 'all',
    )

    return render_detail(**return_data)
