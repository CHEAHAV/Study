import 'package:flutter/material.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      home: HomeScrren(),
    );
  }
}

class HomeScrren extends StatelessWidget {
  HomeScrren({super.key});
  final List<String> image = [
    "a.jpg",
    "b.jpg",
    "c.jpg",
    "d.jpg",
    "e.jpg",
    "f.jpg",
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      drawer: const Drawer(),
      appBar: AppBar(
        backgroundColor: Colors.blue,
      ),
      body: ListView.builder(
          itemCount: image.length,
          itemBuilder: (_, index) => Container(
                width: double.infinity,
                padding: const EdgeInsets.all(8),
                child: Image.asset('assets/images/${image[index]}'),
              )),
    );
  }
}
