import 'package:aba/home.dart';
import 'package:flutter/material.dart';

void main() {
  runApp(MyABA());
}

class MyABA extends StatelessWidget {
  const MyABA({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      home: HomeScreen(),
      debugShowCheckedModeBanner: false,
    );
  }
}
