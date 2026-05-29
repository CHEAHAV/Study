import 'package:flutter/material.dart';

class Service extends StatelessWidget {
  const Service({super.key});

  @override
  Widget build(BuildContext context) {
    return Stack(children: [
      Opacity(
        opacity: 0.9,
        child: Center(
          child: Container(
            width: 350,
            height: 120,
            decoration: BoxDecoration(
              color: const Color.fromARGB(255, 129, 131, 133),
              borderRadius: BorderRadius.circular(25),
            ),
            child: Container(
              margin: EdgeInsets.only(left: 10, right: 10),
              decoration:
                  BoxDecoration(borderRadius: BorderRadius.circular(10)),
              child: ListView(
                scrollDirection: Axis.horizontal,
                children: [
                  Container(
                    width: 70,
                    margin: EdgeInsets.only(top: 10, bottom: 10, left: 2),
                    decoration: BoxDecoration(
                      borderRadius: BorderRadius.circular(20),
                    ),
                    child: Column(
                      children: [
                        Container(
                          width: 60,
                          height: 60,
                          decoration: BoxDecoration(
                            borderRadius: BorderRadius.circular(10),
                            color: Colors.red,
                          ),
                        ),
                        SizedBox(
                          height: 2,
                        ),
                        Flexible(
                            child: SingleChildScrollView(
                          child: Container(
                              width: 60,
                              decoration: BoxDecoration(),
                              child: Text('dataddddddddddd')),
                        )),
                      ],
                    ),
                  ),
                  Container(
                    width: 70,
                    margin: EdgeInsets.only(top: 10, bottom: 10, left: 10),
                    decoration: BoxDecoration(
                      borderRadius: BorderRadius.circular(20),
                    ),
                    child: Column(
                      children: [
                        Container(
                          width: 60,
                          height: 60,
                          decoration: BoxDecoration(
                            borderRadius: BorderRadius.circular(10),
                            color: Colors.red,
                          ),
                        ),
                        SizedBox(
                          height: 2,
                        ),
                        Flexible(
                            child: SingleChildScrollView(
                          child: Container(
                              width: 60,
                              decoration: BoxDecoration(),
                              child: Text('dataddddddddddd')),
                        )),
                      ],
                    ),
                  ),
                  Container(
                    width: 70,
                    margin: EdgeInsets.only(top: 10, bottom: 10, left: 10),
                    decoration: BoxDecoration(
                      borderRadius: BorderRadius.circular(20),
                    ),
                    child: Column(
                      children: [
                        Container(
                          width: 60,
                          height: 60,
                          decoration: BoxDecoration(
                            borderRadius: BorderRadius.circular(10),
                            color: Colors.red,
                          ),
                        ),
                        SizedBox(
                          height: 2,
                        ),
                        Flexible(
                            child: SingleChildScrollView(
                          child: Container(
                              width: 60,
                              decoration: BoxDecoration(),
                              child: Text('dataddddddddddd')),
                        )),
                      ],
                    ),
                  ),
                  Container(
                    width: 70,
                    margin: EdgeInsets.only(top: 10, bottom: 10, left: 10),
                    decoration: BoxDecoration(
                      borderRadius: BorderRadius.circular(20),
                    ),
                    child: Column(
                      children: [
                        Container(
                          width: 60,
                          height: 60,
                          decoration: BoxDecoration(
                            borderRadius: BorderRadius.circular(10),
                            color: Colors.red,
                          ),
                        ),
                        SizedBox(
                          height: 2,
                        ),
                        Flexible(
                            child: SingleChildScrollView(
                          child: Container(
                              width: 60,
                              decoration: BoxDecoration(),
                              child: Text('dataddddddddddd')),
                        )),
                      ],
                    ),
                  ),
                  Container(
                    width: 70,
                    margin: EdgeInsets.only(top: 10, bottom: 10, left: 10),
                    decoration: BoxDecoration(
                      borderRadius: BorderRadius.circular(20),
                    ),
                    child: Column(
                      children: [
                        Container(
                          width: 60,
                          height: 60,
                          decoration: BoxDecoration(
                            borderRadius: BorderRadius.circular(10),
                            color: Colors.red,
                          ),
                        ),
                        SizedBox(
                          height: 2,
                        ),
                        Flexible(
                            child: SingleChildScrollView(
                          child: Container(
                              width: 60,
                              decoration: BoxDecoration(),
                              child: Text('dataddddddddddd')),
                        )),
                      ],
                    ),
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
    ]);
  }
}
