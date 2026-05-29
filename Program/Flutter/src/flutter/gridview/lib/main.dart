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
    List list = [1, 2, 3, 4, 5, 6];
    return Scaffold(
        appBar: AppBar(
          backgroundColor: Colors.blue,
          leading: const Icon(Icons.menu),
          centerTitle: true,
          title: const Text(
            "GridView",
            style: TextStyle(fontSize: 20, color: Colors.white),
          ),
          actions: const [
            Icon(
              Icons.search,
              color: Colors.white,
            ),
            Icon(
              Icons.person,
              color: Colors.white,
            ),
            SizedBox(width: 20),
          ],
        ),
        body: GridView.count(
            crossAxisCount: 3,
            crossAxisSpacing: 2,
            mainAxisSpacing: 2,
            children: List.generate(
                list.length,
                (index) => Container(
                      height: 100,
                      width: 100,
                      color: Colors.green,
                      child: Center(
                        child: Text(
                          list[index].toString(),
                          style: const TextStyle(
                              fontSize: 30, fontWeight: FontWeight.bold),
                        ),
                      ),
                    ))));
  }
}
