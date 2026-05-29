import 'package:flutter/material.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      home: HomeScreen(),
    );
  }
}

class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        leading: const Icon(Icons.menu, color: Colors.white),
        backgroundColor: Colors.blue,
        title: const Text(
          'Photos',
          style: TextStyle(
            fontSize: 25,
            color: Colors.white,
          ),
        ),
        actions: const [
          Icon(Icons.search, color: Colors.white),
          SizedBox(width: 20),
          Icon(Icons.person, color: Colors.white),
          SizedBox(width: 20),
        ],
      ),
      body: const Column(
        children: [
          ListTile(
            leading: CircleAvatar(
              child: Text('1'),
            ),
            title: Text('Mr. Dara'),
            subtitle: Text('data'),
            trailing: Icon(Icons.delete),
          ),
          Card(
            child: ListTile(
              leading: CircleAvatar(
                child: Text('2'),
              ),
              title: Text('Mrs. Nara'),
              subtitle: Text('data'),
              trailing: Icon(Icons.delete),
            ),
          ),
        ],
      ),
    );
  }
}
