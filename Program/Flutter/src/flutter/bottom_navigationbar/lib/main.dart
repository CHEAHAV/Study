import 'package:flutter/material.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      debugShowCheckedModeBanner: false,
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
        backgroundColor: Colors.blue,
        leading: const Icon(
          Icons.home,
          color: Colors.white,
        ),
        centerTitle: true,
        title: const Text("Khmer news",
            style: TextStyle(
                fontSize: 20,
                fontWeight: FontWeight.bold,
                color: Colors.white)),
        actions: const [
          Icon(
            Icons.menu,
            color: Colors.white,
          ),
          SizedBox(
            width: 20,
          )
        ],
      ),
      body: Image.network(
          "https://www.diamondartclub.com/cdn/shop/files/happy-snoopy-diamond-art-painting-43468564955329.jpg?v=1704670272&width=3000"),
      bottomNavigationBar: const BottomAppBar(
          color: Colors.blue,
          child: Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              Icon(
                Icons.home_filled,
                color: Colors.white,
              ),
              Icon(Icons.movie_creation_outlined, color: Colors.white),
              Icon(Icons.shop, color: Colors.white),
              Icon(
                Icons.real_estate_agent,
                color: Colors.white,
              )
            ],
          )),
    );
  }
}
