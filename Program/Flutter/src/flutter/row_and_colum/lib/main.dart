import 'package:flutter/material.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      home: Homepage(),
    );
  }
}

class Homepage extends StatelessWidget {
  const Homepage({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      drawer: const Drawer(),
      appBar: AppBar(
        leading: const Icon(
          Icons.menu,
          color: Colors.white,
        ),
        backgroundColor: Colors.green,
        title: const Text('Applications 1',
            style: TextStyle(fontSize: 25, color: Colors.white)),
      ),
      body: const Row(
        mainAxisAlignment: MainAxisAlignment.spaceAround,
        children: [
          Text('Hello', style: TextStyle(fontSize: 25, color: Colors.red)),
          Text('Flutter', style: TextStyle(fontSize: 25, color: Colors.red)),
          Text('App', style: TextStyle(fontSize: 25, color: Colors.red)),
        ],
      ),
    );
  }
}
