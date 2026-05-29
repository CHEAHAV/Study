import 'package:flutter/material.dart';

class Funtion extends StatelessWidget {
  const Funtion({super.key});

  @override
  Widget build(BuildContext context) {
    return Stack(children: [
      Opacity(
        opacity: 0.9,
        child: Center(
          child: Container(
            width: 350,
            height: 360,
            decoration: BoxDecoration(
              color: const Color.fromARGB(255, 129, 131, 133),
              borderRadius: BorderRadius.circular(25),
            ),
          ),
        ),
      ),
    ]);
  }
}
