import 'package:flutter/material.dart';

import 'package:sqflite/sqflite.dart';
import 'package:test2/MVC/databasemodel.dart';

class Cartview extends StatefulWidget {
  const Cartview({super.key});

  @override
  State<Cartview> createState() => _CartviewState();
}

class _CartviewState extends State<Cartview> {
  final BookDatabase database = BookDatabase();
  List<Map<String, dynamic>> list = [];
  late Database db;

  @override
  void initState() {
    _initializeDatabase();
    super.initState();
  }

  Future<void> _deleteData(int id) async {
    try {
      await database.deleteData(db, id);
      list = await database.retrieveData(db);
      setState(() {});
    } catch (e) {
      print('Error deleting data: $e');
    }
  }

  Future<void> _initializeDatabase() async {
    try {
      db = await database.openDB();
      list = await database.retrieveData(db);
      setState(() {});
    } catch (e) {
      // Handle any errors during initialization
      print('Error initializing database: $e');
    }
  }

  Future<void> _insertData() async {
    try {
      await database.insertData(db);
      list = await database.retrieveData(db);
      setState(() {});
    } catch (e) {
      // Handle any errors during data insertion
      print('Error inserting data: $e');
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        backgroundColor: Colors.amber,
        title: const Text(
          'C A R T  V I E W',
          style: TextStyle(color: Colors.white),
        ),
      ),
      body: Center(
        child: list.isEmpty
            ? const CircularProgressIndicator()
            : ListView.builder(
                itemCount: list.length,
                itemBuilder: (context, index) {
                  final book = list[index];
                  return Padding(
                    padding: const EdgeInsets.all(8.0),
                    child: Container(
                      decoration: BoxDecoration(
                          borderRadius: BorderRadius.circular(12),
                          color: const Color.fromARGB(255, 202, 198, 198)
                              .withOpacity(0.7)),
                      child: ListTile(
                        trailing: IconButton(
                          icon: const Icon(
                            Icons.delete,
                            color: Colors.red,
                          ),
                          onPressed: () {
                            // Example delete
                            _deleteData(book['id']);
                          },
                        ),
                        title: Text(
                          'ID: ${book['id']}, Name: ${book['name']}, Author: ${book['author']}',
                        ),
                      ),
                    ),
                  );
                },
              ),
      ),
      floatingActionButton: FloatingActionButton(
        backgroundColor:
            const Color.fromARGB(255, 242, 230, 234).withOpacity(0.7),
        onPressed: () {
          _insertData();
        },
        child: const Icon(
          Icons.favorite,
          color: Colors.red,
        ),
      ),
    );
  }
}
