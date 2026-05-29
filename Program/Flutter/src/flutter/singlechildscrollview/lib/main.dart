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
        backgroundColor: Colors.green,
        leading: const Icon(Icons.menu, color: Colors.white),
        title: const Text(
          "photos",
          style: TextStyle(fontSize: 20, color: Colors.white),
        ),
        actions: const [
          Icon(Icons.search, color: Colors.white),
          SizedBox(width: 20),
          Icon(Icons.person, color: Colors.white),
          SizedBox(width: 20),
        ],
      ),
      body: SingleChildScrollView(
        child: Column(
          children: [
            Container(
              height: 300,
              width: double.infinity,
              color: Colors.blue,
              child: const Image(
                  image: NetworkImage(
                      "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcTiC8rSlf9bRzTByNdr5BmJi1Kqucg4jB2gcA&s")),
            ),
            Container(
              height: 300,
              width: double.infinity,
              color: Colors.red,
              child: const Image(
                  image: NetworkImage(
                      "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRXBRQNOitlj3v4ZCHI-YEqY6BsKheu6kJXxw&s")),
            ),
            Container(
              height: 300,
              width: double.infinity,
              color: Colors.yellow,
              child: const Image(
                  image: NetworkImage(
                      "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSV3JWyx1_DSwSc83MaHwZQ698QAY80OszUpA&s")),
            ),
            Container(
              height: 300,
              width: double.infinity,
              color: Colors.orange,
              child: const Image(
                  image: NetworkImage(
                      "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRKNCA3PjVWzNyGrLCZQSSueThUgpg13YcipQ&s")),
            ),
            Container(
              height: 300,
              width: double.infinity,
              color: Colors.brown,
              child: const Image(
                  image: NetworkImage(
                      "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRnuxeqXhZF2gs0VLfe-1AOPrp1eZY-eYCkbg&s")),
            ),
          ],
        ),
      ),
    );
  }
}
