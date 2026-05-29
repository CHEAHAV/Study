import 'package:flutter/material.dart';

void main() {
  runApp(Myapp());
}

class Myapp extends StatelessWidget {
  const Myapp({super.key});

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
        centerTitle: true,
        backgroundColor: const Color.fromARGB(255, 3, 76, 137),
        title: Text(
          'Home Screen',
          style: TextStyle(color: Colors.red),
        ),
      ),
      body: Container(
        constraints: BoxConstraints(
          maxHeight: 400,
          maxWidth: 600,
        ),
        alignment: Alignment.center,
        decoration: BoxDecoration(
          shape: BoxShape.circle,
          gradient: LinearGradient(
              begin: Alignment.topLeft,
              end: Alignment.bottomLeft,
              stops: [
                0.1,
                0.5,
                0.9
              ],
              colors: [
                Color(0xff0000ff),
                Color(0xff00ff00),
                Color(0xffff0000)
              ]),
          boxShadow: [
            BoxShadow(color: Colors.red, blurRadius: 10, spreadRadius: 2),
          ],
        ),
        transform: Matrix4.rotationZ(0.3),
        margin: EdgeInsets.all(20),
        padding: EdgeInsets.only(top: 20),
        child: Text(
          'Flutter',
          style: TextStyle(
              fontSize: 50, fontWeight: FontWeight.bold, color: Colors.white),
        ),
      ),
    );
  }
}
