import 'package:carousel_slider/carousel_slider.dart';
import 'package:flutter/material.dart';
import 'package:smooth_page_indicator/smooth_page_indicator.dart';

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
  final myitems = [
    Image.asset('assets/images/img01.jpg'),
    Image.asset('assets/images/img02.jpg'),
    Image.asset('assets/images/img03.jpg'),
    Image.asset('assets/images/img04.jpg'),
    Image.asset('assets/images/img05.jpg'),
    Image.asset('assets/images/img06.jpg'),
    Image.asset('assets/images/img07.jpg'),
    Image.asset('assets/images/img08.jpg'),
    Image.asset('assets/images/img09.jpg'),
    Image.asset('assets/images/img10.jpg'),
    Image.asset('assets/images/img11.jpg'),
    Image.asset('assets/images/img12.jpg'),
    Image.asset('assets/images/img13.jpg'),
    Image.asset('assets/images/img14.jpg'),
    Image.asset('assets/images/img15.jpg'),
    Image.asset('assets/images/img16.jpg'),
    Image.asset('assets/images/img17.jpg'),
    Image.asset('assets/images/img18.jpg'),
    Image.asset('assets/images/img19.jpg'),
    Image.asset('assets/images/img20.jpg'),
  ];
  int myCurrentIndex = 0;

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text(
          "Image Slide Show",
          style: TextStyle(
              fontSize: 24, fontWeight: FontWeight.bold, color: Colors.white),
        ),
        centerTitle: true,
        backgroundColor: Colors.blue,
      ),
      backgroundColor: const Color.fromARGB(255, 90, 87, 86),
      body: SingleChildScrollView(
        child: Column(
          children: [
            CarouselSlider(
                items: myitems,
                options: CarouselOptions(
                  autoPlay: true,
                  height: 200,
                  autoPlayCurve: Curves.fastOutSlowIn,
                  autoPlayAnimationDuration: Duration(milliseconds: 800),
                  autoPlayInterval: Duration(seconds: 2),
                  enlargeCenterPage: true,
                  aspectRatio: 2,
                  onPageChanged: (index, reason) => setState(() {
                    myCurrentIndex = index;
                  }),
                )),
            SizedBox(
              height: 20,
            ),
            AnimatedSmoothIndicator(
              activeIndex: myCurrentIndex,
              count: myitems.length,
              effect: WormEffect(
                dotHeight: 8,
                dotWidth: 8,
                dotColor: Colors.red,
                spacing: 5,
                paintStyle: PaintingStyle.fill,
              ),
            ),
          ],
        ),
      ),
    );
  }
}
