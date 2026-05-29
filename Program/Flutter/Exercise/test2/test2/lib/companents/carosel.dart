import 'package:carousel_slider/carousel_slider.dart';
import 'package:flutter/material.dart';

class CarouselComponents extends StatefulWidget {
  const CarouselComponents({super.key});

  @override
  _CarouselComponentsState createState() => _CarouselComponentsState();
}

class _CarouselComponentsState extends State<CarouselComponents> {
  @override
  Widget build(BuildContext context) {
    return CarouselSlider(
      options: CarouselOptions(height: 400.0),
      items: [1, 2, 3, 4, 5].map((i) {
        return Builder(
          builder: (BuildContext context) {
            return Container(
              width: MediaQuery.of(context).size.width,
              margin:const  EdgeInsets.symmetric(horizontal: 5.0),
              decoration:const  BoxDecoration(
                color: Colors.amber,
              ),
              child: Center(
                child: Text(
                  'Item $i',
                  style:const TextStyle(fontSize: 16.0),
                ),
              ),
            );
          },
        );
      }).toList(),
    );
  }
}
