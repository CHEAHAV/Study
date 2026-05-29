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
  //set controller to set position on item
  final imageController = ScrollController();

//add item when scroll end
  @override
  initState() {
    super.initState();
    imageController.addListener(() {
      if (imageController.position.pixels ==
          imageController.position.maxScrollExtent) {
        listImage.add(
            'https://wallpapers.com/images/featured/picture-en3dnh2zi84sgt3t.jpg');
        setState(() {});
      }
      // ignore: avoid_print
      print(imageController.position.pixels);
    });
  }

  List<String> listImage = [
    'https://wallpapers.com/images/featured/picture-en3dnh2zi84sgt3t.jpg',
    'https://img.freepik.com/free-photo/nature-landscape-with-hand-holding-frame_23-2149389976.jpg',
    'https://static.vecteezy.com/system/resources/thumbnails/025/181/412/small/picture-a-captivating-scene-of-a-tranquil-lake-at-sunset-ai-generative-photo.jpg',
    'https://wallpapers.com/images/featured/picture-en3dnh2zi84sgt3t.jpg',
    'https://img.freepik.com/free-photo/nature-landscape-with-hand-holding-frame_23-2149389976.jpg',
    'https://static.vecteezy.com/system/resources/thumbnails/025/181/412/small/picture-a-captivating-scene-of-a-tranquil-lake-at-sunset-ai-generative-photo.jpg',
    'https://wallpapers.com/images/featured/picture-en3dnh2zi84sgt3t.jpg',
    'https://img.freepik.com/free-photo/nature-landscape-with-hand-holding-frame_23-2149389976.jpg',
    'https://static.vecteezy.com/system/resources/thumbnails/025/181/412/small/picture-a-captivating-scene-of-a-tranquil-lake-at-sunset-ai-generative-photo.jpg',
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        centerTitle: true,
        backgroundColor: Colors.blue,
        title: Text(
          'Controller',
          style: TextStyle(
              fontSize: 24, fontWeight: FontWeight.bold, color: Colors.white),
        ),
      ),
      body: ListView.builder(
          itemBuilder: (context, index) {
            return Column(
              children: [
                Text('Item $index'),
                Image.network(listImage[index]),
              ],
            );
          },
          itemCount: listImage.length,
          controller: imageController),
      floatingActionButton: Row(
        mainAxisAlignment: MainAxisAlignment.spaceAround,
        children: [
          FloatingActionButton(
            child: Icon(Icons.refresh),
            onPressed: () {
              setState(() {
                //imageController.jumpTo(0);
                imageController.animateTo(
                    imageController.position.minScrollExtent,
                    duration: Duration(seconds: 1),
                    curve: Curves.easeIn);
              });
            },
          ),
          FloatingActionButton(
            child: Icon(Icons.arrow_downward),
            onPressed: () {
              setState(() {
                imageController.animateTo(
                    imageController.position.maxScrollExtent,
                    duration: Duration(seconds: 1),
                    curve: Curves.easeIn);
              });
            },
          )
        ],
      ),
    );
  }
}
