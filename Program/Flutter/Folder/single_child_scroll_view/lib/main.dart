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
        backgroundColor: Colors.blue,
        iconTheme: IconThemeData(color: Colors.white),
        title: Text(
          "Single Child Scroll View",
          style: TextStyle(
              fontSize: 24, fontWeight: FontWeight.bold, color: Colors.white),
        ),
        centerTitle: true,
      ),
      body: SingleChildScrollView(
        child: Column(
          children: [
            Container(
                margin: EdgeInsets.only(left: 10),
                constraints: BoxConstraints(
                  maxHeight: 300,
                  maxWidth: 350,
                ),
                decoration: BoxDecoration(
                    color: Colors.green,
                    image: DecorationImage(
                        image: NetworkImage(
                            'https://dynamic-media-cdn.tripadvisor.com/media/photo-o/13/f8/5c/05/picture-lake.jpg?w=900&h=500&s=1'),
                        fit: BoxFit.cover))),
            Divider(),
            Container(
                margin: EdgeInsets.only(left: 10),
                constraints: BoxConstraints(
                  maxHeight: 300,
                  maxWidth: 350,
                ),
                decoration: BoxDecoration(
                    color: Colors.green,
                    image: DecorationImage(
                        image: NetworkImage(
                            'https://dynamic-media-cdn.tripadvisor.com/media/photo-o/13/f8/5c/05/picture-lake.jpg?w=900&h=500&s=1'),
                        fit: BoxFit.cover))),
            Divider(),
            Container(
                margin: EdgeInsets.only(left: 10),
                constraints: BoxConstraints(
                  maxHeight: 300,
                  maxWidth: 350,
                ),
                decoration: BoxDecoration(
                    color: Colors.green,
                    image: DecorationImage(
                        image: NetworkImage(
                            'https://dynamic-media-cdn.tripadvisor.com/media/photo-o/13/f8/5c/05/picture-lake.jpg?w=900&h=500&s=1'),
                        fit: BoxFit.cover))),
            Divider(),
            Container(
                margin: EdgeInsets.only(left: 10),
                constraints: BoxConstraints(
                  maxHeight: 300,
                  maxWidth: 350,
                ),
                decoration: BoxDecoration(
                    color: Colors.green,
                    image: DecorationImage(
                        image: NetworkImage(
                            'https://dynamic-media-cdn.tripadvisor.com/media/photo-o/13/f8/5c/05/picture-lake.jpg?w=900&h=500&s=1'),
                        fit: BoxFit.cover))),
            Divider(),
            Container(
                margin: EdgeInsets.only(left: 10),
                constraints: BoxConstraints(
                  maxHeight: 300,
                  maxWidth: 350,
                ),
                decoration: BoxDecoration(
                    color: Colors.green,
                    image: DecorationImage(
                        image: NetworkImage(
                            'https://dynamic-media-cdn.tripadvisor.com/media/photo-o/13/f8/5c/05/picture-lake.jpg?w=900&h=500&s=1'),
                        fit: BoxFit.cover))),
            Divider(),
            Container(
                margin: EdgeInsets.only(left: 10),
                constraints: BoxConstraints(
                  maxHeight: 300,
                  maxWidth: 350,
                ),
                decoration: BoxDecoration(
                    color: Colors.green,
                    image: DecorationImage(
                        image: NetworkImage(
                            'https://dynamic-media-cdn.tripadvisor.com/media/photo-o/13/f8/5c/05/picture-lake.jpg?w=900&h=500&s=1'),
                        fit: BoxFit.cover))),
            Divider(),
          ],
        ),
      ),
    );
  }
}
