import 'package:flutter/material.dart';

void main() {
  runApp(MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      home: HomeScreen(),
      debugShowCheckedModeBanner: false,
    );
  }
}

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        backgroundColor: Colors.blue,
        centerTitle: true,
        title: Text(
          "Flutter Demo",
          style: TextStyle(color: Colors.red, fontWeight: FontWeight.bold),
        ),
      ),
      body: Container(
        constraints: BoxConstraints(
          maxWidth: 150,
          maxHeight: 250,
        ),
        decoration: BoxDecoration(
          //borderRadius: BorderRadius.circular(10),
          shape: BoxShape.circle,
          color: Colors.brown,
          boxShadow: [
            BoxShadow(color: Colors.black, blurRadius: 10, spreadRadius: 2)
          ],
        ),
        padding: EdgeInsets.all(20),
        margin: EdgeInsets.only(left: 80, top: 50),
        transform: Matrix4.rotationZ(0.3),
        alignment: Alignment.center,
        child: Text(
          "Flutter",
          style: TextStyle(
              fontSize: 30, fontWeight: FontWeight.bold, color: Colors.white),
        ),
      ),
    );
  }
}
