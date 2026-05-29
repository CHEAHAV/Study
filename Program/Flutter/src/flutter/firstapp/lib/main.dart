import 'package:flutter/material.dart';
import 'package:flutter/widgets.dart';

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
        backgroundColor: Colors.green,
        centerTitle: true,
        title: const Text(
          'App Title',
          style: TextStyle(
            fontSize: 20,
            color: Colors.white,
          ),
        ),
        actions: const [
          Icon(Icons.add_box,color: Colors.white,),
          SizedBox(width: 10),
          Icon(Icons.notification_add, color: Colors.white,),
          SizedBox(width: 10),
          Icon(Icons.send,color: Colors.white,),
          SizedBox(width: 20),
        ],
      ),
      // body: const Center(
      //   child: Text(
      //     'សួរស្ដីក្មេងៗទាំងអស់គ្នា',
      //     style: TextStyle(
      //       fontSize: 30,
      //       color: Colors.red,
      //       fontWeight: FontWeight.bold,
      //     ),
      //   ),
      // ),

      // body: Container(
      //   width: 300,
      //   height: 50,
      //   color: Colors.blue,
      //   child: const Row(
      //     // គម្រាតស្មើៗគ្នា
      //     mainAxisAlignment: MainAxisAlignment.spaceEvenly,
      //     // ទំហំអក្សរនៅកណ្ដាល
      //     crossAxisAlignment: CrossAxisAlignment.center,
      //     children: [
      //       Text('Block 1'),
      //       Text('Block 2'),
      //     ],
      //   ),
      // ),
    body: Center(
      child: Container(
        width: 300,
        height: 300,
        decoration: const BoxDecoration(
          shape: BoxShape.circle,
          image: DecorationImage(
            fit: BoxFit.cover,
            image: NetworkImage('https://cdn.britannica.com/08/198008-050-46AA11CD/film-still-Boy-Named-Charlie-Brown-1969.jpg?w=300'),
          ),
        ),
      ),
    ),
    );
  }
}
