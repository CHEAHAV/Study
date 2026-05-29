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
      drawer: const Drawer(),
      appBar: AppBar(
        title: const Text('Application 1'),
        backgroundColor: Colors.blue,
        actions: const [
          Icon(Icons.search),
          SizedBox(width: 25),
          Icon(Icons.person),
          SizedBox(width: 25),
        ],
      ),
      // body: Center(
      //   child: Container(
      //     width: 200,
      //     height: 200,
      //     color: Colors.red,
      //     child: const Center(
      //       child: Text('Widget 1'),
      //     ),
      //   ),
      // ),
      body: Row(
        children: [
          Expanded(
            child: Container(
              height: 200,
              color: Colors.green,
            ),
          ),
          Expanded(
            child: Container(
              height: 200,
              color: Colors.yellow,
              child: const Center(
                child: Text('Widget 1'),
              ),
            ),
          )
        ],
      ),
    );
  }
}

mixin color {}
