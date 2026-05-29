import 'package:flutter/material.dart';
import 'package:get/get.dart';
import 'package:getx/home/first_screen.dart';

void mian() {
  runApp(const Myapp());
}

class Myapp extends StatelessWidget {
  const Myapp({super.key});

  @override
  Widget build(BuildContext context) {
    return GetMaterialApp(
      debugShowCheckedModeBanner: false,
      home: FirstScreen(),
    );
  }
}
