import 'package:flutter/material.dart';

class Government extends StatelessWidget {
  Government({super.key});
  final mystyle =
      TextStyle(fontSize: 14, fontWeight: FontWeight.bold, color: Colors.white);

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
                  BoxDecoration(borderRadius: BorderRadius.circular(20)),
              child: ListView(
                scrollDirection: Axis.horizontal,
                children: [
                  Container(
                    margin: EdgeInsets.only(
                      top: 10,
                      bottom: 10,
                    ),
                    height: 120,
                    width: 80,
                    child: Column(
                      children: [
                        Container(
                          height: 60,
                          width: 60,
                          decoration: BoxDecoration(
                              image: DecorationImage(
                                  image: AssetImage('assets/images/nssf.jpg'),
                                  fit: BoxFit.cover),
                              borderRadius: BorderRadius.circular(10)),
                        ),
                        SizedBox(height: 2),
                        Flexible(
                          child: Container(
                            margin: EdgeInsets.only(left: 10, right: 10),
                            child: SingleChildScrollView(
                              child: Text(
                                'NSSF Self-emmmmm',
                                style: mystyle,
                                textAlign: TextAlign.center,
                              ),
                            ),
                          ),
                        )
                      ],
                    ),
                  ),
                  Container(
                    margin: EdgeInsets.only(top: 10, bottom: 10),
                    height: 120,
                    width: 80,
                    decoration: BoxDecoration(),
                    child: Column(
                      children: [
                        Container(
                          height: 60,
                          width: 60,
                          decoration: BoxDecoration(
                              image: DecorationImage(
                                  image: AssetImage('assets/images/ppshv.jpg'),
                                  fit: BoxFit.cover),
                              borderRadius: BorderRadius.circular(10)),
                        ),
                        SizedBox(height: 2),
                        Flexible(
                          child: Container(
                            margin: EdgeInsets.only(left: 10, right: 10),
                            child: SingleChildScrollView(
                              child: Text(
                                'PPSHV Express',
                                style: mystyle,
                                textAlign: TextAlign.center,
                              ),
                            ),
                          ),
                        )
                      ],
                    ),
                  ),
                  Container(
                    margin: EdgeInsets.only(top: 10, bottom: 10),
                    height: 120,
                    width: 80,
                    decoration: BoxDecoration(),
                    child: Column(
                      children: [
                        Container(
                          height: 60,
                          width: 60,
                          decoration: BoxDecoration(
                              image: DecorationImage(
                                  image:
                                      AssetImage('assets/images/foreigner.jpg'),
                                  fit: BoxFit.cover),
                              borderRadius: BorderRadius.circular(10)),
                        ),
                        SizedBox(height: 2),
                        Flexible(
                          child: Container(
                            margin: EdgeInsets.only(left: 10, right: 10),
                            child: SingleChildScrollView(
                              child: Text(
                                'Foreigner',
                                style: mystyle,
                                textAlign: TextAlign.center,
                              ),
                            ),
                          ),
                        )
                      ],
                    ),
                  ),
                  Container(
                    margin: EdgeInsets.only(top: 10, bottom: 10),
                    height: 120,
                    width: 80,
                    decoration: BoxDecoration(),
                    child: Column(
                      children: [
                        Container(
                          height: 60,
                          width: 60,
                          decoration: BoxDecoration(
                              image: DecorationImage(
                                  image: AssetImage('assets/images/nssf1.jpg'),
                                  fit: BoxFit.cover),
                              borderRadius: BorderRadius.circular(10)),
                        ),
                        SizedBox(height: 2),
                        Flexible(
                          child: Container(
                            margin: EdgeInsets.only(left: 10, right: 10),
                            child: SingleChildScrollView(
                              child: Text(
                                'NSSF',
                                style: mystyle,
                                textAlign: TextAlign.center,
                              ),
                            ),
                          ),
                        )
                      ],
                    ),
                  ),
                  Container(
                    margin: EdgeInsets.only(top: 10, bottom: 10),
                    height: 120,
                    width: 80,
                    decoration: BoxDecoration(),
                    child: Column(
                      children: [
                        Container(
                          height: 60,
                          width: 60,
                          decoration: BoxDecoration(
                              image: DecorationImage(
                                  image:
                                      AssetImage('assets/images/general.jpg'),
                                  fit: BoxFit.cover),
                              borderRadius: BorderRadius.circular(10)),
                        ),
                        SizedBox(height: 2),
                        Flexible(
                          child: Container(
                            margin: EdgeInsets.only(left: 10, right: 10),
                            child: SingleChildScrollView(
                              child: Text(
                                'General Department of Customs and Excise',
                                style: mystyle,
                                textAlign: TextAlign.center,
                              ),
                            ),
                          ),
                        )
                      ],
                    ),
                  ),
                  Container(
                    margin: EdgeInsets.only(top: 10, bottom: 10),
                    height: 120,
                    width: 80,
                    decoration: BoxDecoration(),
                    child: Column(
                      children: [
                        Container(
                          height: 60,
                          width: 60,
                          decoration: BoxDecoration(
                              image: DecorationImage(
                                  image:
                                      AssetImage('assets/images/workers.jpg'),
                                  fit: BoxFit.cover),
                              borderRadius: BorderRadius.circular(10)),
                        ),
                        SizedBox(height: 2),
                        Flexible(
                          child: Container(
                            margin: EdgeInsets.only(left: 10, right: 10),
                            child: SingleChildScrollView(
                              child: Text(
                                'Workers Phusical',
                                style: mystyle,
                                textAlign: TextAlign.center,
                              ),
                            ),
                          ),
                        )
                      ],
                    ),
                  ),
                  Container(
                    margin: EdgeInsets.only(top: 10, bottom: 10),
                    height: 120,
                    width: 80,
                    decoration: BoxDecoration(),
                    child: Column(
                      children: [
                        Container(
                          height: 60,
                          width: 60,
                          decoration: BoxDecoration(
                              image: DecorationImage(
                                  image:
                                      AssetImage('assets/images/license.jpg'),
                                  fit: BoxFit.cover),
                              borderRadius: BorderRadius.circular(10)),
                        ),
                        SizedBox(height: 2),
                        Flexible(
                          child: Container(
                            margin: EdgeInsets.only(left: 10, right: 10),
                            child: SingleChildScrollView(
                              child: Text(
                                'License & Business',
                                style: mystyle,
                                textAlign: TextAlign.center,
                              ),
                            ),
                          ),
                        )
                      ],
                    ),
                  ),
                  Container(
                    margin: EdgeInsets.only(top: 10, bottom: 10),
                    height: 120,
                    width: 80,
                    decoration: BoxDecoration(),
                    child: Column(
                      children: [
                        Container(
                          height: 60,
                          width: 60,
                          decoration: BoxDecoration(
                              image: DecorationImage(
                                  image:
                                      AssetImage('assets/images/license.jpg'),
                                  fit: BoxFit.cover),
                              borderRadius: BorderRadius.circular(10)),
                        ),
                        SizedBox(height: 2),
                        Flexible(
                          child: Container(
                            margin: EdgeInsets.only(left: 10, right: 10),
                            child: SingleChildScrollView(
                              child: Text(
                                'Vehicle Inspec',
                                style: mystyle,
                                textAlign: TextAlign.center,
                              ),
                            ),
                          ),
                        )
                      ],
                    ),
                  ),
                  Container(
                    margin: EdgeInsets.only(top: 10, bottom: 10),
                    height: 120,
                    width: 80,
                    decoration: BoxDecoration(),
                    child: Column(
                      children: [
                        Container(
                          height: 60,
                          width: 60,
                          decoration: BoxDecoration(
                              image: DecorationImage(
                                  image:
                                      AssetImage('assets/images/license.jpg'),
                                  fit: BoxFit.cover),
                              borderRadius: BorderRadius.circular(10)),
                        ),
                        SizedBox(height: 2),
                        Flexible(
                          child: Container(
                            margin: EdgeInsets.only(left: 10, right: 10),
                            child: SingleChildScrollView(
                              child: Text(
                                'Vehicle Inspec',
                                style: mystyle,
                                textAlign: TextAlign.center,
                              ),
                            ),
                          ),
                        )
                      ],
                    ),
                  ),
                  Container(
                    margin: EdgeInsets.only(top: 10, bottom: 10),
                    height: 120,
                    width: 80,
                    decoration: BoxDecoration(),
                    child: Column(
                      children: [
                        Container(
                          height: 60,
                          width: 60,
                          decoration: BoxDecoration(
                              image: DecorationImage(
                                  image:
                                      AssetImage('assets/images/workers.jpg'),
                                  fit: BoxFit.cover),
                              borderRadius: BorderRadius.circular(10)),
                        ),
                        SizedBox(height: 2),
                        Flexible(
                          child: Container(
                            margin: EdgeInsets.only(left: 10, right: 10),
                            child: SingleChildScrollView(
                              child: Text(
                                'Workbook',
                                style: mystyle,
                                textAlign: TextAlign.center,
                              ),
                            ),
                          ),
                        )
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
