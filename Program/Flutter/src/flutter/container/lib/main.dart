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
        backgroundColor: Colors.green,
        leading: const Icon(Icons.menu, color: Colors.white),
        centerTitle: true,
        title: const Text(
          'FirstApp',
          style: TextStyle(fontSize: 25, color: Colors.white),
        ),
        actions: const [
          Icon(Icons.search, color: Colors.white),
          SizedBox(width: 20),
          Icon(Icons.person, color: Colors.white),
          SizedBox(width: 20),
        ],
      ),
      body: const Column(
        mainAxisAlignment: MainAxisAlignment.spaceAround,
        children: [
          Image(
              image: NetworkImage(
                  'https://www.usatoday.com/gcdn/-mm-/4a4d4a1a940ad8caef81ce4191401d3882d637d8/c=539-0-1809-1270/local/-/media/2015/11/03/USATODAY/USATODAY/635821552048664889-899-070-101-4K-UniversalColor-WB-crop.jpg')),
          SizedBox(width: 100),
        ],
      ),
    );
  }
}
