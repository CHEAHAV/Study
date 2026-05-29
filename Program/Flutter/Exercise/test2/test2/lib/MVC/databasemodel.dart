import 'package:path/path.dart';
import 'package:sqflite/sqflite.dart';
import 'package:test2/MVC/Model.dart';

class BookDatabase {
  Future<Database> openDB() async {
    // Get the path to the documents directory
    final databasesPath = await getDatabasesPath();
    final path = join(databasesPath, 'my_database.db');

    // Open the database
    return openDatabase(
      path,
      onCreate: (db, version) async {
        // Create tables
        await db.execute('''
          CREATE TABLE my_table (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            author TEXT
          )
        ''');
      },
      version: 1,
    );
  }

  Future<void> insertData(Database db) async {
    await db.insert(
      'my_table', // Corrected table name
      {'name': 'Flutter', 'author': 'theara'},
      conflictAlgorithm: ConflictAlgorithm.replace,
    );
  }

  Future<List<Map<String, dynamic>>> retrieveData(Database db) async {
    return await db.query('my_table'); // Corrected table name
  }

  insertBook(Database db, Book book) {}
  Future<void> deleteData(Database db, int id) async {
    await db.delete(
      'my_table',
      where: 'id = ?',
      whereArgs: [id],
    );
  }
}
