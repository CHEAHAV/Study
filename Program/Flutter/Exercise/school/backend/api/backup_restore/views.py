import math
from lib.helper import loadSystemDate
from main import app
from datetime import datetime
import shutil,time
from config import *
from core.lib import getLang as ___
import subprocess, psycopg2, sqlite3
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
import core.lib as core_lib
from core.security import User, Annotated, get_current_active_user
from fastapi import Depends, File, UploadFile, logger, status, HTTPException
from lib.render_api import render_detail, response_msg
from starlette.responses import FileResponse
from core.db import engine, db
from core.redis import redis_client
import json
from core.logger import eodLogger

class KhemarakMigration(object):
    """docstring for CLS_Migration"""

    def alterAddColumn(self):
        print('Starting migration..........')
        sql = ''' SELECT * FROM pg_catalog.pg_tables WHERE schemaname NOT IN ('pg_catalog', 'information_schema'); '''
        AlterAddFieldSql = ''
        PostAlterSQL = ''
        Module = __import__("main")
    
        # Ensure the connection is open
        with engine.connect() as connection:
            result = connection.execute(sql)
    
            # List all table in postgresql
            for row in result:
                TableName 	=	row[1]
            if hasattr(Module,TableName):
                print(TableName)
                PostgresFieldObjScript = ''' SELECT column_name, character_maximum_length,data_type,numeric_precision,numeric_scale,numeric_precision_radix,numeric_scale
                                FROM information_schema.columns
                                WHERE table_schema = 'public'
                                    AND table_name   = '%s' '''%TableName
                TableLiveObj    =   getattr(Module, row[1])
                PostgresFieldObj = db.execute(PostgresFieldObjScript)
                DicFieldInPostgres = {}

                # Add all column in table and length of field into dictionary	
                for PostField in PostgresFieldObj:
                    DicFieldInPostgres.update({PostField[0]:{'length':PostField[1],'type':PostField[2], 'precision':PostField[3], 'scale':PostField[4]}})

                # List all variable in class model
                for c in TableLiveObj.__table__.columns:
                    FieldName 		= 	c.name
                    DefaultValue 	=	str(c.default).replace("ColumnDefault(",'').replace(")",'') if c.default and not 'Sequence' in str(c.default) else  "''"	
                    FieldType 		= 	str(c.type).lower()			

                    # check if field is not exist in table, meaning this is new field
                    if DicFieldInPostgres.get(FieldName,'ISNULL')=='ISNULL':
                                
                        if 'integer' in FieldType or 'numeric' in FieldType:
                            DefaultValue =	DefaultValue if DefaultValue != 0 else 0
                            if type(DefaultValue) != int and type(DefaultValue) != float:
                                DefaultValue = 0

                        SQLScript = 'ALTER TABLE "%s" ADD COLUMN "%s" %s;'\
                                    %(TableName,FieldName,FieldType)
            
                        PostSQLScript = 'UPDATE "%s" SET "%s"=%s WHERE "%s" IS NULL;'\
                                            %(TableName,FieldName,str(DefaultValue),FieldName)
                        AlterAddFieldSql 	+= SQLScript
                        PostAlterSQL 		+= PostSQLScript
                    
                    # this field is already exist and then check if length or type is different
                    else:
                        if 'numeric' in FieldType:
                            if int(c.type.precision)!=int(DicFieldInPostgres.get(FieldName).get('precision')) or \
                                int(c.type.scale)!=int(DicFieldInPostgres.get(FieldName).get('scale')):
                                SQLScript 	=	'ALTER TABLE "%s" ALTER COLUMN "%s" TYPE %s;'%(TableName,FieldName,FieldType)
                                AlterAddFieldSql += SQLScript

                        if 'varchar' in FieldType: 
                            FieldLength = DicFieldInPostgres.get(FieldName).get('length')
                            try:
                                if int(FieldLength)<int(c.type.length):
                                    SQLScript 	=	'ALTER TABLE "%s" ALTER COLUMN "%s" TYPE %s;'%(TableName,FieldName,FieldType)
                                    AlterAddFieldSql += SQLScript
                            except Exception as e:
                                print(e)
                                pass
        print('AlterAddFieldSql',AlterAddFieldSql)
        if AlterAddFieldSql or PostAlterSQL:
            try:
                if AlterAddFieldSql:
                    db.execute(AlterAddFieldSql)
                    db.commit()

                if PostAlterSQL:
                    try:
                        db.execute(PostAlterSQL)
                        db.commit()
                    except Exception as e:
                        raise e
            except Exception as e:
                raise e

    def runScript(self):
        VbVersion 		=	_Version_.replace('v','')
        DatabaseVersion = 	''
        ObjDatabaseVersion 	=	MKT_MIGRATION_DATABASE.query.first()
        if ObjDatabaseVersion:
            DatabaseVersion 	=	ObjDatabaseVersion.CurrentVersion.replace('v','') if ObjDatabaseVersion.CurrentVersion else ''

        AllVBVersion  		=		 glob.glob(VB_PATH + "migration/version/v*.py") 
        SortVersion    		=        []		#Use for sort all vb version file
        #Sort version file
        for File in AllVBVersion:
             #Cut file EX: v1.2.0.py to 1.2.0
            Version =  File.split('version/v')[1].replace('.py','')
            SortVersion.append(Version)
            SortVersion.sort(key=StrictVersion)

        # print 'AllVBVersion',SortVersion

        for version in SortVersion:
            CompareVersion = LooseVersion(version) > LooseVersion(DatabaseVersion) and LooseVersion(version)<= LooseVersion(VbVersion)
            if CompareVersion:
                # Module 		= 		__import__('migration.version.v%s'%version)
                # print 'Module',Module
                open_file, file_name, description = imp.find_module('migration/version/v%s'%version) 
                #import module of version file
                try:
                    imp.load_module('migration/version/v'+version, open_file, file_name, description) 
                except Exception as e:
                    raise e
                # print 'version==========>',version
    def updateVersion(self):
        try:
            CreateDate 			=	str(time.strftime('%Y-%m-%d %H:%M:%S'))
            DatabaseVersion 	=	''

            ObjDatabaseVersion 	=	MKT_MIGRATION_DATABASE.query.first()
            if ObjDatabaseVersion:
                DatabaseVersion 	=	ObjDatabaseVersion.CurrentVersion
            else:
                ObjDatabaseVersion 	=	MKT_MIGRATION_DATABASE()

            if DatabaseVersion == '' or DatabaseVersion != _Version_:
                ObjDatabaseVersion.Branch 			=	'HO'
                ObjDatabaseVersion.Status 			=	'AUTH'
                ObjDatabaseVersion.Curr 			=	'0'
                ObjDatabaseVersion.Inputter			=	'System'
                ObjDatabaseVersion.Createdon 		=	CreateDate
                ObjDatabaseVersion.Authorizer 		=	'System'
                ObjDatabaseVersion.Authorizeon 		=	CreateDate
                ObjDatabaseVersion.FromVersion 		=	DatabaseVersion
                ObjDatabaseVersion.CurrentVersion 	=	_Version_
                ObjDatabaseVersion.UpdateDate 		=	CreateDate
                ObjDatabaseVersion.Description 		=	'This database is on version %s'%__Version__
                db.add(ObjDatabaseVersion)
                db.commit()
        except Exception as e:
            db.rollback()
            raise e


    def execute(self):
        # db.create_all()
        print('\nStarting Alter Table...!')
        self.alterAddColumn()
        print('Finished Alter Table 100%')
        # self.runScript()
        # self.updateVersion()

@app.post('/api/v1/wb/restore-db', tags=['Backup Restore'])
def restoreDB(
    current_user: Annotated[User, Depends(get_current_active_user)], 
    lang:str='en', 
    type:str='eod', 
    file_name:str=''
):
    try:
        if not core_lib.check_role_permission(current_user.id, 'Restore', 'EP'):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=core_lib.getLang('permission_denied', lang=lang))

        DBName = file_name
        Type   = type
    
        if redis_client.get('db_restore') == 1:
            return {
                'ok'          : False,
                'status'      : 400,
                'title'       : 'List BR Log',
                "message"     : 'Database is being restored, please wait a moment',
                "error"       : {},
                'data'        : {},
                "redirect_url": '',
                "request_id"  : app.state.request_id
            }
            
        # Mark database is restoring
        redis_client.set('db_restore', 1)
        if DBName:
            saveBRDBLog(DBName,'Restore',current_user)
            pg_restore = os.getenv('PG_RESTORE') if os.getenv("ENVIROMENT")=='dev' else '/bin/pg_restore'
            
            create_db('localhost',  os.getenv('DB_NAME'), '5432', os.getenv('DB_USER'), os.getenv('DB_PASSWORD'))
            process = subprocess.Popen(
                [pg_restore,
                 '--no-owner',
                 '--dbname=postgresql://{}:{}@{}:{}/{}'.format(os.getenv('DB_USER'),
                                                                 os.getenv('DB_PASSWORD'),
                                                                 'localhost',
                                                                 '5432', os.getenv('DB_NAME')),
                 '-v',
                 '%s/backupdb/%s/%s'%(BASE_DIR,Type,DBName)],
                stdout=subprocess.PIPE
            )
            process.communicate()

            if int(process.returncode) != 0:
                return {
                    'ok': False,
                    'status': 400,
                    'title': 'List BR Log',
                    "message": ___('restore_error', lang=lang),
                    "error": {},
                    'data': {},
                    "redirect_url": "",
                    "request_id": app.state.request_id
                }
                
            KhemarakMigration().execute()
            # Mark database is restored
            redis_client.set('db_restore', 0)
            
            # Reset eod running status
            redis_client.set('eod_running', json.dumps({
                'status'  : 'idle',
                'datetime': None
            }))
            
            return {
                'ok': True,
                'status': 200,
                'title': 'List BR Log',
                "message": ___('restore_success', lang=lang),
                "error": {},
                'data': {},
                "redirect_url": "",
                "request_id": app.state.request_id
            }
            
        else:
            redis_client.set('db_restore', 0)
            return {
                'ok': False,
                'status': 400,
                'title': 'List BR Log',
                "message": ___('restore_error', lang=lang),
                "error": {},
                'data': {},
                "redirect_url": "",
                "request_id": app.state.request_id
            }

    except Exception as e:
        print(str(e),'error')
        redis_client.set('db_restore', 0)
        return {
            'ok': False,
            'status': 400,
            'title': 'List BR Log',
            "message": ___('restore_error', lang=lang),
            "error": {},
            'data': {},
            "redirect_url": "",
            "request_id": app.state.request_id
        }

    finally:
        pass

def create_db(db_host, database, db_port, user_name, user_password):
        try:
                con = psycopg2.connect(dbname='postgres', port=db_port, user=user_name, host=db_host, password=user_password)
                con.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)

        except Exception as e:
                print(e)
                exit(1)

        con.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)
        cur = con.cursor()
        try:
                cur.execute("SELECT pg_terminate_backend(pg_stat_activity.pid) FROM pg_stat_activity where pg_stat_activity.datname = '%s'"%(os.getenv('DB_NAME')));
                cur.execute("DROP DATABASE {} ;".format(database))
        except Exception as e:
                print('DB does not exist, nothing to drop')
        cur.execute("CREATE DATABASE {} ;".format(database))
        cur.execute("GRANT ALL PRIVILEGES ON DATABASE {} TO {} ;".format(database, user_name))
        return database
    
@app.get('/api/v1/wb/reset-restore-progress', tags=['Backup Restore'])
def reset_restore_progress(
    current_user: Annotated[User, Depends(get_current_active_user)]
):
    redis_client.set('db_restore', 0)
    return {
        'ok': True,
        'status': 200,
        'title': 'Reset Restore Progress',
        "message": 'Restore progress has been reset',
        "error": {},
        'data': {},
        "request_id": app.state.request_id
    }
        

@app.put('/api/v1/wb/update-backup-db', tags=['Backup Restore'])
def updateDescriptionDB(
    current_user: Annotated[User, Depends(get_current_active_user)],
    lang:str='en',
    ID:str='',
    Description:str='',
):
    dbsqlite = sqlite3.connect(BASE_DIR+'/backupdb/db_log.sql')
    try:
        if ID:
            cursor = dbsqlite.cursor()			
            cursor.execute('''UPDATE KMR_BACKUP_RESTORE SET description = ? WHERE ID = ? ''',
                            (Description,ID,))
            dbsqlite.commit()
            return {
                'ok': True,
                'status': 200,
                'title': 'Update Backup DB',
                "message": ___('data_retrieved_successful', lang=lang),
                "error": {},
                'data': {},
                "request_id": app.state.request_id
            }
        else:
            
            return {
                'ok': True,
                'status': 400,
                'title': 'Update Backup DB',
                "message": ___('record_not_found', lang=lang),
                "error": {},
                'data': {},
                "request_id": app.state.request_id
            }

    except Exception as e:
        dbsqlite.rollback()
        
        return {
            'ok': True,
            'status': 500,
            'title': 'Update Backup DB',
            "message": ___('error', lang=lang),
            "error": {},
            'data': {},
            "request_id": app.state.request_id
        }
    finally:
        dbsqlite.close()

# @app.route(PrefixUrl+'/view-all-db')
# @login_required
# @angkorSecurity()
# def viewAllDB():
# 	dbsqlite = sqlite3.connect('/var/www/sqlite/db_log.sql')
# 	try:
# 		dbsqlite.row_factory = sqlite3.Row
# 		cursor = dbsqlite.cursor()
# 		cursor.execute(''' SELECT * FROM KMR_BACKUP_RESTORE ''')
# 		ListHeader 	=	['ID','Description','Type','FileName','Size','CreatedDate','Branch']
# 		ListAllData = []
# 		for row in cursor:
# 			ListAllData.append({
# 				'ID':row['ID'],'Description':row['Description'],'Type':row['Type'],'FileName':row['FileName'],'Size':row['FileSize'],
# 				'CreatedDate':row['CreatedDate'],'Branch':row['Branch']
# 				})

# 		StandardFormat = standardReturn(live=ListAllData)
# 		total, used, free = shutil.disk_usage("//")

# 		PerUsage 	=	(used/total)*100 
# 		TotalSpace 	=	"%d GB" % (total // (2**30))
# 		TotalUsed 	=	"%d GB" % (used // (2**30))
# 		TotalFree 	=	"%d GB" % (free // (2**30))

# 		StandardFormat.update({'usage':PerUsage,'totalSpace':TotalSpace,'totalUsed':TotalUsed,'totalFree':TotalFree,'header':ListHeader})
    
# 		return render_template('core/listBackupRestore.html',**StandardFormat)
# 	except Exception as e:
# 		dbsqlite.rollback()
# 		flash(str(e),'error')
# 		StandardFormat = standardReturn(message={'message':[str(e)]},redirect=Redirect)
# 		return jsonify(StandardFormat),406
# 	finally:
# 		dbsqlite.close()

@app.get('/api/v1/wb/get-br-user-log', tags=['Backup Restore'])
def get_backup_DB_list(current_user: Annotated[User, Depends(get_current_active_user)],
    lang:str='en',
    page: int=1,
    size: int=10
):
    dbsqlite = sqlite3.connect(BASE_DIR+'/backupdb/db_log.sql')
    try:
        dbsqlite.row_factory = sqlite3.Row
        cursor = dbsqlite.cursor()
        cursor.execute(f'''SELECT * FROM KMR_BR_LOG LIMIT {size} OFFSET {page}''')
        ListHeader 	=	[
            {"field": "ID", "text": "ID"},
            {"field": "FileName", "text": "FileName"},
            {"field": "Description", "text": "Description"},
            {"field": "Operation", "text": "Operation"},
            {"field": "CreatedBy", "text": "CreatedBy"},
            {"field": "CreatedDate", "text": "CreatedDate"},
        ]
        ListAllData = []
        for row in cursor:
            print(row['ID'],row['FileName'])
            ListAllData.append({
                'ID':row['ID'],
                'Description':row['Description'],
                'Operation':row['Operation'],
                'FileName':row['FileName'],
                'CreatedDate':row['CreatedDate'],
                'Branch':row['Branch'],
                'CreatedBy':row['CreatedBy']
            })

        cursor.execute(''' SELECT COUNT(*) FROM KMR_BR_LOG''')
        total = cursor.fetchone()[0]
        t_page = math.ceil(total/size)
        
        return {
            'ok': True,
            'status': 200,
            'title': 'List BR Log',
            "message": ___('data_retrieved_successful', lang=lang),
            "error": {},
            'data': {
                # 'header': ListHeader,
                'lists':ListAllData,
                'total': total,
                'page': page,
                'size': size,
                't_page': t_page
            },
            "redirect_url": "",
            "request_id": app.state.request_id
        }
    
    except Exception as e:
        print(e)
        return_data = dict(
            status=False,
            title='List BR Log',
            message='Something wrong',
            module = 'backup',
            )
        return render_detail(**return_data)
    
    finally:
        dbsqlite.close()


@app.post('/api/v1/wb/upload-backup-db', tags=['Backup Restore'])
async def post_upload_backup_db(current_user: Annotated[User, Depends(get_current_active_user)], 
    lang:str='en', 
    backup_type:str='eod', 
    description:str='',
    file: UploadFile = File(...)
):
    try:
        if not core_lib.check_role_permission(current_user.id, 'Restore', 'EP'):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=core_lib.getLang('permission_denied', lang=lang))

        Type        = backup_type
        Description = description
    
        original_name   = file.filename
        DBName          = '%s'%(str(datetime.now()).split('.')[0].replace(' ','').replace('','').replace(':','').replace('-',''))
        FileName        = 'u%s%s_%s'%(Type,DBName, original_name)
        allow_extension = ['bak']
        file_extension  = Path(file.filename).suffix.lower()[1:]
        
        # Validate file extension
        if file_extension not in allow_extension:
            msg="Invalid file extension. Only files with extension %s are allowed."%(', '.join(allow_extension))
            return response_msg('File Upload', msg, 400, False)

        file.file.seek(0, 2)
        file_size = file.file.tell()

        # move the cursor back to the beginning
        await file.seek(0)

        # more than 100 MB
        if file_size > 100 * 1024 * 1024:
            return response_msg('File Upload', "File too large", 400, False)

        file_name = file.filename
        upload_path = BASE_DIR + '/backupdb/%s/'%(Type)

        if not Type:
            return response_msg('File Upload', f"Type is required {Type}", 400, False)
        
        if not os.path.exists(upload_path):
            os.makedirs(upload_path)
            
        if os.path.exists("%s%s"%(upload_path, FileName)):
            return response_msg('File Upload', "File already exists", 400, False)
        
        with open("%s%s"%(upload_path, FileName), "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)             

        dbsqlite = sqlite3.connect(BASE_DIR+'/backupdb/db_log.sql')
            
        FileSize 	 = '{:,.0f}'.format(os.path.getsize('%s%s'%(upload_path,FileName))/float(1<<20))+" MB"
        DateTimeNow  = datetime.now()
        UserID 		 = current_user.id
        Branch 		 = current_user.working_branch
        dbsqlite.execute('''INSERT INTO KMR_BACKUP_RESTORE(FileName, Description, FileSize, CreatedDate,AuthorizeDate,
                Authorizer,Branch,CreatedBy,CurrNo,CurrData,Type
            )
                VALUES(?,?,?,?,?,?,?,?,?,?,?)''',(FileName,Description,FileSize,DateTimeNow,DateTimeNow,
                                                    UserID,Branch,UserID,'0','AUTH',Type,
                                            ))
        dbsqlite.commit()
        saveBRDBLog(FileName,'Upload', current_user)
            
        return response_msg(
            title='Back Up', 
            msg='Upload database file successfully', 
            code=200, 
            data={
                'file_name': file_name,
                'new_file_name': FileName,
            }, 
            status=True
        )
        
    
    except Exception as e:
        print(e)
        raise
        
 
 
@app.get('/api/v1/wb/get-backup-db-list', tags=['Backup Restore'])
def get_backup_DB_list(current_user: Annotated[User, Depends(get_current_active_user)], 
    lang:str='en',
    page:int=1,
    size:int=10
):
    dbsqlite = sqlite3.connect(BASE_DIR+'/backupdb/db_log.sql')
    if page > 0: page = page - 1
    try:
        dbsqlite.row_factory = sqlite3.Row
        cursor = dbsqlite.cursor()
        cursor.execute(f''' SELECT * FROM KMR_BACKUP_RESTORE ORDER BY ID DESC LIMIT {size} OFFSET {page*size}''')
        ListHeader 	=	[
            {"field": "ID", "text": "ID"},
            {"field": "Description", "text": "Description"},
            {"field": "Type", "text": "Type"},
            {"field": "FileName", "text": "FileName"},
            {"field": "Size", "text": "Size"},
            {"field": "CreatedDate", "text": "CreatedDate"},
        ]
        ListAllData = []
        count = 0
        for row in cursor:
            print(row['ID'],row['FileName'])
            count +=1
            ListAllData.append({
                'ID':row['ID'],
                'Description':row['Description'],
                'Type':row['Type'],
                'FileName':row['FileName'],
                'Size':row['FileSize'],
                'CreatedDate':row['CreatedDate'],
                'Branch':row['Branch']
            })
        cursor.execute(''' SELECT COUNT(*) FROM KMR_BACKUP_RESTORE''')
        total = cursor.fetchone()[0]
        t_page = math.ceil(total/size)
        
        return {
            'ok': True,
            'status': 200,
            'title': 'List Backup',
            "message": ___('data_retrieved_successful', lang=lang),
            "error": {},
            'data': {
                'header': ListHeader,
                'lists':ListAllData,
                "meta_data": {
                    "total": total,
                    "total_page": t_page,
                    "current_page": page,
                    "size": size
                }
            },
            "request_id": app.state.request_id
        }
    
    except Exception as e:
        print(e)
        return_data = dict(
            status=False,
            title='List Backup',
            message='Something wrong',
            module = 'backup',
            )
        return render_detail(**return_data)
    
    finally:
        dbsqlite.close()

@app.post('/api/v1/wb/backup-db', tags=['Backup Restore'])
def post_backup_db(
    current_user: Annotated[User, Depends(get_current_active_user)], 
    lang:str='en', 
    type:str='eod', 
    description:str=''
):
    try:
        if not core_lib.check_role_permission(db, current_user, 'Backup', 'EP'):
            raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=core_lib.getLang('permission_denied', lang=lang))

        return backup_db(type, lang, description, current_user)
    
    except Exception as e:
        raise e
    
def backup_db(type = 'eod', lang = 'en', description = '', current_user = None):
    try:
        Path 		= BASE_DIR+'/backupdb/'
        Type 		= type
        Description = description

        SystemDate 	= str(loadSystemDate(db)).replace('-','')
        DBName 		= '%s_%s'%(SystemDate,str(datetime.now()).replace(' ','_').replace('-','').replace(':','').replace('.','_'))
        FileName    = 'db_%s_%s.bak'%(Type,DBName)
        pg_dump     = os.getenv('PG_DUMP') if os.getenv("ENVIROMENT")=='dev' else '/bin/pg_dump'

        # ReturnCode 	= os.system('pg_dump --format custom --blobs --verbose --file "%s%s/%s" "%s"'%(Path,Type,FileName,os.getenv('DB_NAME')))
        process = subprocess.Popen(
            [pg_dump,
                '--dbname=postgresql://{}:{}@{}:{}/{}'.format(os.getenv('DB_USER'),
                                                                os.getenv('DB_PASSWORD'),
                                                                'localhost',
                                                                '5432', os.getenv('DB_NAME')),
                '-Fc',
                '-f', '%s/backupdb/%s/%s'%(BASE_DIR,Type,FileName),
                '-v'],
            stdout=subprocess.PIPE
        )
        output = process.communicate()[0]
        ReturnCode = int(process.returncode)
        eodLogger.debug(f'ReturnCode {ReturnCode}')
        if ReturnCode == 0:
            dbsqlite = sqlite3.connect(BASE_DIR+'/backupdb/db_log.sql')
                
            FileSize 	 = '{:,.0f}'.format(os.path.getsize('%s%s/%s'%(Path,Type,FileName))/float(1<<20))+" MB"
            DateTimeNow  = datetime.now()
            UserID 		 = current_user.id if current_user else None
            Branch 		 = current_user.token_working_branch_id if current_user else None
            dbsqlite.execute('''INSERT INTO KMR_BACKUP_RESTORE(FileName, Description, FileSize, CreatedDate,AuthorizeDate,
                    Authorizer,Branch,CreatedBy,CurrNo,CurrData,Type
                )
                    VALUES(?,?,?,?,?,?,?,?,?,?,?)''',(FileName,Description,FileSize,DateTimeNow,DateTimeNow,
                                                        UserID,Branch,UserID,'0','AUTH',Type,
                                                ))
            dbsqlite.commit()
            dbsqlite.close()
            saveBRDBLog(FileName,'Backup', current_user)
            
            eodLogger.debug(f'{type.upper()} backup file name: {FileName}')
            # Delay execution to release CPU & RAM
            # time.sleep(10)

        return response_msg(
            title='Back Up', 
            msg='Database backup successfully', 
            code=200, 
            data={
                'FileName': FileName
            }, 
            status=True
        )
    
    except Exception as e:
        eodLogger.debug(str(e))
        raise e
     

@app.get('/api/v1/wb/download-db', tags=['Backup Restore'])
def downloadDB(
    current_user: Annotated[User, Depends(get_current_active_user)], 
    lang:str='en', 
    type:str='eod', 
    file_name:str=''
):
    Type = type
    DBName = file_name
    Path = '%s/backupdb/%s/%s'%(BASE_DIR,Type,DBName)
    if not os.path.exists(Path):
        return {
            'ok': False,
            'status': 400,
            'title': 'Download DB',
            "message": ___('record_not_found', lang=lang),
            "error": {},
            'data': {},
            "redirect_url": "",
            "request_id": app.state.request_id
        }

    saveBRDBLog(DBName,'Download',current_user)

    return FileResponse(Path, media_type='application/octet-stream',filename=DBName)


@app.delete('/api/v1/wb/delete-db', tags=['Backup Restore'])
def deleteDB(
    current_user: Annotated[User, Depends(get_current_active_user)], 
    id: str, 
    lang: str = 'en'
):
    dbsqlite = sqlite3.connect(BASE_DIR+'/backupdb/db_log.sql')
    try:
        
        cursor = dbsqlite.cursor()
        ID 		= id
        SqL = 'SELECT * FROM KMR_BACKUP_RESTORE WHERE ID=%s;'%ID
        cursor.execute(SqL)
        Obj = cursor.fetchone()

        if Obj:
            FileName = Obj[1]
            RemoveFilePath = 'rm -rf %s/backupdb/%s/%s'%(BASE_DIR,Obj[11],Obj[1])
            DateTimeNow  = datetime.now()
            UserID 		 = current_user.id
            Branch 		 = current_user.working_branch
           
            SqlDelete = 'DELETE FROM KMR_BACKUP_RESTORE WHERE ID=%s ;'%ID
            cursor.execute(SqlDelete)
            os.system(RemoveFilePath)
            dbsqlite.commit()
            saveBRDBLog(FileName,'Delete',current_user)

            return {
                'ok': True,
                'status': 200,
                'title': 'Download DB',
                "message": ___('record_deleted', lang=lang),
                "error": {},
                'data': {},
                "redirect_url": "",
                "request_id": app.state.request_id
            }
        
        return {
            'ok': False,
            'status': 400,
            'title': 'Delete Backup DB',
            "message": ___('record_deleted', lang=lang),
            "error": {},
            'data': {},
            "redirect_url": "",
            "request_id": app.state.request_id
        }
    
    except Exception as e:
        # raise(e)
        logger.error(e)
        dbsqlite.rollback()
        print(str(e),'error')
        return {
            'ok': False,
            'status': 400,
            'title': 'Delete DB',
            "message": ___('record_deleted', lang=lang),
            "error": {},
            'data': {},
            "redirect_url": "",
            "request_id": app.state.request_id
        }
    finally:
        dbsqlite.close()

def saveBRDBLog(FileName,Operation,current_user,Description=''):
    try:
        Branch			= current_user.token_working_branch_id if current_user else None
        UserID			= current_user.id if current_user else None
        DateTimeNow	= datetime.now().strftime('%Y-%m-%d %H:%M:%S')

        dbsqlite = sqlite3.connect(BASE_DIR+'/backupdb/db_log.sql')
        dbsqlite.execute(
            '''INSERT INTO KMR_BR_LOG(FileName, Description, Operation, CreatedDate,Branch,CreatedBy)
                VALUES(?,?,?,?,?,?)''',
                (FileName,Description,Operation,DateTimeNow,Branch,UserID)
        )
        dbsqlite.commit()
        dbsqlite.close()
    except Exception as e:
        raise e
    
    
    
# @app.get('/api/v1/wb/view-restore-db')
# def viewRestoreDB():
#     dbsqlite = sqlite3.connect(BASE_DIR+'/db_log.sql')
#     try:
#         dbsqlite.row_factory = sqlite3.Row
#         cursor = dbsqlite.cursor()
#         cursor.execute(''' SELECT * FROM KMR_BACKUP_RESTORE ''')
#         ListHeader 	=	['ID','Description','Type','FileName','Size','CreatedDate','Branch']
#         ListAllData = []
#         for row in cursor:
#             ListAllData.append({
#                 'ID':row['ID'],'Description':row['Description'],'Type':row['Type'],'FileName':row['FileName'],'Size':row['FileSize'],
#                 'CreatedDate':row['CreatedDate'],'Branch':row['Branch']
#                 })

#         StandardFormat = standardReturn(live=ListAllData)
#         total, used, free = shutil.disk_usage("//")

#         PerUsage 	=	(used/total)*100 
#         TotalSpace 	=	"%d GB" % (total // (2**30))
#         TotalUsed 	=	"%d GB" % (used // (2**30))
#         TotalFree 	=	"%d GB" % (free // (2**30))

#         StandardFormat.update({'usage':PerUsage,'totalSpace':TotalSpace,'totalUsed':TotalUsed,'totalFree':TotalFree,'header':ListHeader})
    
#         return render_template('v2/frontend/backupRestore/restore.html',**StandardFormat)
#     except Exception as e:
#         dbsqlite.rollback()
#         flash(str(e),'error')
#         StandardFormat = standardReturn(message={'message':[str(e)]},redirect=PrefixUrl+'/view-restore-db')
#         return jsonify(StandardFormat),406
#     finally:
#         dbsqlite.close()

  
# @app.get('/api/v1/wb/backup-db')
# def backupDB(current_user: Annotated[User, Depends(get_current_active_user)], lang: str = 'kh'):
#     if not core_lib.check_role_permission(current_user.id, 'FRMC_BACKUP_RESTORE', 'EP'):
#         raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=core_lib.getLang('permission_denied', lang=lang))

#     if not checkPermission(operation='new',formName='FRMC_BACKUP_RESTORE'):
#         return jsonify({'message':'Permission Denied'}),406

#     dbsqlite = sqlite3.connect(BASE_DIR+'/db_log.sql')
#     try:
#         # cursor = dbsqlite.cursor()
#         Path 		= BASE_DIR+'/backupdb/'
#         Type 		= request.args.get('type','eod')
#         IsUpload 	= request.args.get('isupload','no')
#         Description = request.args.get('description')
#         if not Description:
#             Redirect 	=	PrefixUrl+'/view-restore-db'
#             if IsUpload == 'no':
#                 Redirect 	=	PrefixUrl+'/view-backup-db'
#             print('Description field is required.','error')
#             # StandardFormat = standardReturn(message={'message':['Description field is required.']},redirect=Redirect)
#             # return jsonify(StandardFormat),406
#             return {'ok': False, 'status': 400, 'title': 'Backup DB', "message": 'Description field is required.', "error": {}, 'data': {}, "redirect_url": "", "request_id": app.state.request_id}

#         if IsUpload == 'no':
#             SystemDate 	= ''#loadSystemDate().replace('-','')
#             DBName 		= '%s_%s'%(SystemDate,str(datetime.now()).replace(' ','_').replace('-','').replace(':','').replace('.','_'))
#             FileName    = 'db_%s_%s.bak'%(Type,DBName)
#             # ReturnCode 	= os.system('pg_dump --format custom --blobs --verbose --file "%s%s/%s" "%s"'%(Path,Type,FileName,os.getenv('DB_NAME')))
#             process = subprocess.Popen(
#                 ['/bin/pg_dump',
#                  '--dbname=postgresql://{}:{}@{}:{}/{}'.format(os.getenv('DB_USER'),
#                                                                  os.getenv('DB_PASSWORD'),
#                                                                  'localhost',
#                                                                  '5432', os.getenv('DB_NAME')),
#                  '-Fc',
#                  '-f', '%s/backupdb/%s/%s'%(BASE_DIR,Type,FileName),
#                  '-v'],
#                 stdout=subprocess.PIPE
#             )
#             output = process.communicate()[0]
#             ReturnCode = int(process.returncode)
            
#         else:
#             File  = request.files.get('file')
#             if File:
#                 if allowed_file(File.filename):
#                     FileName = secure_filename(File.filename)
#                     SaveFileToPath = '%s%s/%s'%(Path,Type,FileName)
#                     File.save(os.path.abspath(SaveFileToPath))
#                     ReturnCode = 0
#                 else:
#                     flash('File not allow!','error')
#                     StandardFormat = standardReturn(message={'message':['File not allow!']},redirect=PrefixUrl+'/view-restore-db')
#                     return jsonify(StandardFormat),406
#             else:
#                 # Message = 'Backup error plaese kindly contact to administratore'
#                 flash('File is required','error')
#                 StandardFormat = standardReturn(message={'message':['File is required!']},redirect=PrefixUrl+'/view-restore-db')
#                 return jsonify(StandardFormat),406


#         if ReturnCode == 0:
#             Redirect 	=	PrefixUrl+'/view-restore-db'
#             if IsUpload == 'no':
#                 Redirect 	=	PrefixUrl+'/view-backup-db'
                
#             FileSize 	 = '{:,.0f}'.format(os.path.getsize('%s%s/%s'%(Path,Type,FileName))/float(1<<20))+" MB"
#             DateTimeNow  = datetime.now()
#             UserID 		 = current_user.id
#             Branch 		 = current_user.working_branch
#             dbsqlite.execute('''INSERT INTO KMR_BACKUP_RESTORE(FileName, Description, FileSize, CreatedDate,AuthorizeDate,
#                     Authorizer,Branch,CreatedBy,CurrNo,CurrData,Type
#                 )
#                     VALUES(?,?,?,?,?,?,?,?,?,?,?)''',(FileName,Description,FileSize,DateTimeNow,DateTimeNow,
#                                                         UserID,Branch,UserID,'0','AUTH',Type,
#                                                 ))
#             dbsqlite.commit()
#             flash('Database backup successfully.')
#             saveBRDBLog(FileName,'Backup')
#             StandardFormat = standardReturn(message={'message':['Database backup successfully.']},redirect=Redirect)
#             return jsonify(StandardFormat),200	
#         flash('Backup error plaese kindly contact to administrator.','error')
#         StandardFormat = standardReturn(message={'message':['Backup error plaese kindly contact to administrator.']},redirect=PrefixUrl+'/view-backup-db')
#         return jsonify(StandardFormat),406
#     except Exception as e:
#         print(e)
#         dbsqlite.rollback()
#         logger.error(e)
#         StandardFormat = standardReturn(message={'message':[str(e)]},redirect=PrefixUrl+'/view-backup-db')
#         return jsonify(StandardFormat),406
#     finally:
#         dbsqlite.close()
    