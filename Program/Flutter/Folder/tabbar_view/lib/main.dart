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
  static const textStyle =
      TextStyle(fontSize: 20, fontWeight: FontWeight.bold, color: Colors.red);

  @override
  Widget build(BuildContext context) {
    return DefaultTabController(
      length: 4,
      child: Scaffold(
        appBar: AppBar(
          backgroundColor: const Color.fromARGB(255, 126, 130, 132),
          elevation: 0,
          title: Text(
            "Tabar View",
            style: TextStyle(
                fontSize: 24, fontWeight: FontWeight.bold, color: Colors.white),
          ),
          centerTitle: true,
          bottom: TabBar(
              labelColor: Colors.white,
              unselectedLabelColor: Colors.black,
              indicatorColor: Colors.blue,
              indicatorWeight: 5,
              dividerColor: Colors.black,
              tabs: [
                Tab(icon: Icon(Icons.home), text: "Home"),
                Tab(
                  icon: Icon(Icons.hotel),
                  text: "Hotel",
                ),
                Tab(
                  icon: Icon(Icons.school),
                  text: "School",
                ),
                Tab(
                  icon: Icon(Icons.local_post_office),
                  text: "Office",
                )
              ]),
        ),
        body: TabBarView(children: [
          Center(
            child: Container(
              constraints: BoxConstraints(
                minWidth: 200, // Ensure a minimum width
                minHeight: 100, // Ensure a minimum height
                maxWidth: 400,
                maxHeight: 300,
              ),
              decoration: BoxDecoration(
                color: Colors.green, // Now the color will be applied
              ),
              alignment: Alignment.center,
              child: Text(
                "Home",
                style: textStyle,
              ),
            ),
          ),
          Center(
            child: Container(
              constraints: BoxConstraints(
                minWidth: 200, // Ensure a minimum width
                minHeight: 100, // Ensure a minimum height
                maxWidth: 400,
                maxHeight: 300,
              ),
              decoration: BoxDecoration(
                color: Colors.deepPurple, // Now the color will be applied
              ),
              alignment: Alignment.center,
              child: Text(
                "Hotel",
                style: textStyle,
              ),
            ),
          ),
          Center(
            child: Container(
              constraints: BoxConstraints(
                minWidth: 200, // Ensure a minimum width
                minHeight: 100, // Ensure a minimum height
                maxWidth: 400,
                maxHeight: 300,
              ),
              decoration: BoxDecoration(
                color: Colors.yellow, // Now the color will be applied
              ),
              alignment: Alignment.center,
              child: Text(
                "School",
                style: textStyle,
              ),
            ),
          ),
          Center(
            child: Container(
              constraints: BoxConstraints(
                minWidth: 200, // Ensure a minimum width
                minHeight: 100, // Ensure a minimum height
                maxWidth: 400,
                maxHeight: 300,
              ),
              decoration: BoxDecoration(
                color: Colors.blue, // Now the color will be applied
              ),
              alignment: Alignment.center,
              child: Text(
                "Office",
                style: textStyle,
              ),
            ),
          ),
        ]),
      ),
    );
  }
}
