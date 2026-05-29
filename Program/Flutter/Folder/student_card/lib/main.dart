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
        centerTitle: true,
        backgroundColor: const Color.fromARGB(255, 6, 62, 108),
        title: Text(
          'Home Screen',
          style: TextStyle(
              fontSize: 30, fontWeight: FontWeight.bold, color: Colors.white),
        ),
      ),
      body: Container(
        margin: EdgeInsets.only(top: 10, left: 6),
        constraints: BoxConstraints.expand(
          width: 400,
          height: 270,
        ),
        decoration: BoxDecoration(
          gradient: LinearGradient(colors: [
            const Color.fromARGB(255, 54, 121, 175),
            const Color.fromARGB(255, 78, 105, 120),
          ], begin: Alignment.topCenter, end: Alignment.bottomCenter),
          borderRadius: BorderRadius.circular(10),
          boxShadow: [
            BoxShadow(
              color: Colors.black,
              offset: Offset(5, 10),
              blurRadius: 10,
            ),
          ],
        ),
        child: Column(
          children: [
            Row(
              children: [
                Padding(
                  padding: const EdgeInsets.only(left: 30, top: 10),
                  child: Text(
                    "STUDENT",
                    style: TextStyle(
                        fontSize: 24,
                        fontWeight: FontWeight.bold,
                        color: const Color.fromARGB(255, 1, 51, 91)),
                  ),
                ),
              ],
            ),
            Divider(
              color: Colors.black,
            ),
            Row(
              children: [
                Padding(
                  padding: const EdgeInsets.only(left: 30),
                  child: Text(
                    "IDENTITYCARD",
                    style: TextStyle(
                      fontSize: 19,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                ),
              ],
            ),
            SizedBox(
              height: 10,
            ),
            Padding(
              padding: const EdgeInsets.only(left: 20),
              child: Row(
                children: [
                  //text
                  Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text("Studies at"),
                      Text("INTERNATIONAL UNIVERSITY"),
                      SizedBox(
                        height: 10,
                      ),
                      Text("Name"),
                      Text("JONH DOE"),
                      SizedBox(
                        height: 10,
                      ),
                      Text("Born"),
                      Text("08/03/2004"),
                    ],
                  ),
                  //photos
                  Padding(
                    padding: const EdgeInsets.only(left: 60, bottom: 20),
                    child: Column(
                      children: [
                        Container(
                          constraints: BoxConstraints.expand(
                            width: 100,
                            height: 100,
                          ),
                          decoration: BoxDecoration(
                              shape: BoxShape.circle,
                              image: DecorationImage(
                                  image: NetworkImage(
                                      "https://www.w3schools.com/w3images/avatar2.png"),
                                  fit: BoxFit.cover)),
                        ),
                        Text("012 123 123 123")
                      ],
                    ),
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}
