from main import *
from core.db import engine, db
from core.model import Base


class TableMigration(object):
	"""docstring for CLS_Migration"""

	def alterAddColumn(self):
		# print 'Starting migration..........'
		sql = ''' SELECT * FROM pg_catalog.pg_tables WHERE schemaname NOT IN ('pg_catalog', 'information_schema'); '''
		AlterDropFieldSql = ''
		PostAlterSQL = ''
		AlterChangeLengthFieldSql = ''
		Module      =   __import__("main")

		# List all table in postgresql
		# print(db.execute(sql))
		for row in db.execute(sql):
			TableName 	=	row[1]
			# print(TableName)
			if hasattr(Module,TableName.upper()):
				# if TableName[-5:] == '_EDIT':
				# 	AlterDropFieldSql += 'ALTER TABLE "%s" ALTER COLUMN "%s" %s PRIMARY KEY;'\
				# 					%(TableName,'CurrentNo','character varying(10)')

				PostgresFieldObjScript = ''' SELECT column_name, character_maximum_length,data_type,numeric_precision,numeric_scale,numeric_precision_radix,numeric_scale
								FROM information_schema.columns
								WHERE table_schema = 'public'
								  AND table_name   = '%s' '''%TableName
				TableLiveObj    =   getattr(Module, TableName.upper())
				PostgresFieldObj = db.execute(PostgresFieldObjScript)
				DicFieldInPostgres = {}
				FieldInModel = []
				for c in TableLiveObj.__table__.columns:
					FieldInModel.append(c.name)

				# Add all column in table and length of field into dictionary	
				for PostField in PostgresFieldObj:
					if PostField[0] not in FieldInModel:
						print(TableName,PostField[0])
						AlterDropFieldSql += 'ALTER TABLE "%s" DROP COLUMN "%s";'%(TableName,PostField[0])
      
				 
		print('AlterDropFieldSql',AlterDropFieldSql)
		if AlterDropFieldSql:
			try:
				db.execute(AlterDropFieldSql)
				db.commit()
				
			except Exception as e:
				raise e

	def execute(self):
		print('\nStarting Alter Table...!')
		self.alterAddColumn()

		print('Finished Alter Table 100%')
			
TableMigration().execute()