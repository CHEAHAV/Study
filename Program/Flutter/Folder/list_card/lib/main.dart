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
      drawer: Drawer(),
      appBar: AppBar(
        title: Text(
          "List Tile Card",
          style: TextStyle(
              fontSize: 24, fontWeight: FontWeight.bold, color: Colors.white),
        ),
        centerTitle: true,
        backgroundColor: Colors.blue,
      ),
      body: ListView(
        children: [
          Container(
            decoration: BoxDecoration(
              color: const Color.fromARGB(255, 198, 196, 195),
            ),
            child: ListTile(
              //leading
              leading: CircleAvatar(
                backgroundColor: Colors.blue,
                child: Text("1"),
              ),
              //title
              title: Text("List card 1"),
              //subtitle
              subtitle: Text("data"),
              //trailing
              trailing: Icon(Icons.delete),
            ),
          ),
          Cards(),
          Cards(),
          Cards(),
          Cards(),
          Cards(),
          Cards(),
          Cards(),
          Cards(),
        ],
      ),
    );
  }
}

class Cards extends StatelessWidget {
  const Cards({
    super.key,
  });

  @override
  Widget build(BuildContext context) {
    return Card(
      child: Container(
        decoration: BoxDecoration(
          color: const Color.fromARGB(255, 198, 196, 195),
          boxShadow: [
            BoxShadow(
              color: Colors.black,
              offset: Offset(2, 5),
              blurRadius: 10,
            ),
          ],
        ),
        child: ListTile(
          //leading
          leading: CircleAvatar(
            backgroundColor: Colors.blue,
            child: Text("2"),
          ),
          //title
          title: Text("List card 2"),
          //subtitle
          subtitle: Text("data"),
          //trailing
          trailing: Icon(Icons.delete),
        ),
      ),
    );
  }
}
