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
        backgroundColor: Colors.blue,
        leading: const Icon(
          Icons.menu,
          color: Colors.white,
        ),
        centerTitle: true,
        title: const Text("Photos", style: TextStyle(color: Colors.white)),
        actions: const [
          Icon(
            Icons.search,
            color: Colors.white,
          ),
          SizedBox(
            width: 10,
          ),
          Icon(
            Icons.person,
            color: Colors.white,
          ),
          Icon(
            Icons.mobile_friendly,
            color: Colors.white,
          ),
          SizedBox(
            width: 10,
          ),
        ],
      ),
      body: ListView(
        children: [
          Container(
            height: 200,
            width: double.infinity,
            color: Colors.red,
            padding: const EdgeInsets.all(10),
            child: const Image(
              image: NetworkImage(
                  "https://content.presspage.com/uploads/2170/290db6b3-d80a-497a-bd0e-f245418cfb80/1920_pe031214comb-hs.jpg?10000"),
              fit: BoxFit.fill,
            ),
          ),
          Container(
            height: 200,
            width: double.infinity,
            color: Colors.yellow,
            padding: const EdgeInsets.only(left: 10, right: 10, bottom: 10),
            child: const Image(
                image: NetworkImage(
                    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSfEer4A4BKXF9O47zQPNje7T6ZvHC5xrOHeezl-LI7aC2n6H0ty9vUljGv1g&s"),
                fit: BoxFit.fill),
          ),
          Container(
            height: 200,
            width: double.infinity,
            color: Colors.yellow,
            padding: const EdgeInsets.only(left: 10, right: 10, bottom: 10),
            child: const Image(
                image: NetworkImage(
                    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT2xn_KI8y_YNSZXNSGASmMbXGAiyTyLshNvw&s"),
                fit: BoxFit.fill),
          ),
          Container(
            height: 200,
            width: double.infinity,
            color: Colors.yellow,
            padding: const EdgeInsets.only(left: 10, right: 10, bottom: 10),
            child: const Image(
                image: NetworkImage(
                    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSfEer4A4BKXF9O47zQPNje7T6ZvHC5xrOHeezl-LI7aC2n6H0ty9vUljGv1g&s"),
                fit: BoxFit.fill),
          ),
          Container(
            height: 200,
            width: double.infinity,
            color: Colors.yellow,
            padding: const EdgeInsets.only(left: 10, right: 10, bottom: 10),
            child: const Image(
                image: NetworkImage(
                    "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcT2xn_KI8y_YNSZXNSGASmMbXGAiyTyLshNvw&s"),
                fit: BoxFit.fill),
          ),
        ],
      ),
    );
  }
}
