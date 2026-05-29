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
        title: Text(
          "Stack View",
          style: TextStyle(
              fontSize: 24, fontWeight: FontWeight.bold, color: Colors.white),
        ),
        centerTitle: true,
        backgroundColor: Colors.blue,
      ),
      body: Center(
        child: Stack(
          children: [
            Container(
              constraints: BoxConstraints(
                maxWidth: 350,
                maxHeight: 250,
              ),
              decoration: BoxDecoration(
                  color: Colors.green,
                  image: DecorationImage(
                      image: NetworkImage(
                          'https://dynamic-media-cdn.tripadvisor.com/media/photo-o/13/f8/5c/05/picture-lake.jpg?w=900&h=500&s=1'),
                      fit: BoxFit.cover)),
            ),
            Container(
              constraints: BoxConstraints(
                maxWidth: 100,
                maxHeight: 100,
              ),
              decoration: BoxDecoration(
                  color: Colors.blue,
                  shape: BoxShape.circle,
                  image: DecorationImage(
                      image: NetworkImage(
                          'https://i.pinimg.com/474x/2a/cc/19/2acc19ce66fb3708738981b727ddcf89.jpg'),
                      fit: BoxFit.cover)),
            ),
            Container(
              margin: EdgeInsets.only(left: 30, top: 50),
              constraints: BoxConstraints(
                maxHeight: 50,
                maxWidth: 50,
              ),
              child: Icon(
                Icons.home,
                color: Colors.brown,
              ),
            ),
          ],
        ),
      ),
    );
  }
}
