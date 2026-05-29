import 'package:flutter/material.dart';

class Favorites extends StatelessWidget {
  const Favorites({super.key});

  @override
  Widget build(BuildContext context) {
    return Stack(children: [
      Opacity(
        opacity: 0.9,
        child: Center(
          child: Container(
            width: 350,
            height: 100,
            decoration: BoxDecoration(
              color: const Color.fromARGB(255, 129, 131, 133),
              borderRadius: BorderRadius.circular(25),
            ),
            child: ListView(
              scrollDirection: Axis.horizontal,
              children: [
                Container(
                  margin: EdgeInsets.all(7),
                  width: 90,
                  decoration: BoxDecoration(
                      color: Colors.blue,
                      borderRadius: BorderRadius.circular(10)),
                  child: Column(
                    children: [
                      Container(
                        margin: EdgeInsets.only(right: 45, top: 2),
                        width: 40,
                        height: 40,
                        decoration: BoxDecoration(
                            color: Colors.red,
                            borderRadius: BorderRadius.circular(50)),
                      ),
                      SizedBox(
                        height: 2,
                      ),
                      Container(
                        width: 85,
                        height: 40,
                        decoration: BoxDecoration(
                          color: Colors.amber,
                        ),
                        child: SingleChildScrollView(
                            child: Text('ddddddddddddddddddddddddddddddd')),
                      )
                    ],
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    ]);
  }
}
