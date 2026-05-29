from main import *
from core.db import engine, db
from core.model import Base


class TableMigration(object):
  """docstring for CLS_Migration"""

  def alterAddColumn(self):
    # print 'Starting migration..........'
    sql = ''' SELECT * FROM pg_catalog.pg_tables WHERE schemaname NOT IN ('pg_catalog', 'information_schema'); '''
    Sql = ''
    Module      =   __import__("main")

    unused_table = []
    for row in db.execute(sql):
      TableName 	=	row[1]
      # print(TableName)
      if not hasattr(Module,TableName.upper()):
        unused_table.append(TableName)
    
    print('unused_table',unused_table)
    # for table in unused_table:
    #   try:
    #     print('ALTER TABLE',table)
    #     db.execute(f'drop table {table}')
    #   except Exception as e:
    #     print('Error:',e)
    #     pass

  def execute(self):
    print('\nStarting Alter Table...!')
    self.alterAddColumn()

    print('Finished Alter Table 100%')
      
TableMigration().execute()