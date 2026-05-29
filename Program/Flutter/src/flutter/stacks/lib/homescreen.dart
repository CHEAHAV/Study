// ignore_for_file: file_names

import 'package:flutter/material.dart';

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      home: HomeScreen(),
    );
  }
}

class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      drawer: const Drawer(),
      appBar: AppBar(
        backgroundColor: Colors.blue,
        leading: const Icon(Icons.menu),
        centerTitle: true,
        title: const Text(
          "Stacks",
          style: TextStyle(fontSize: 20, color: Colors.white),
        ),
      ),
      body: Center(
        child: Stack(
          children: [
            // ignore: sized_box_for_whitespace
            Container(
              height: 200,
              width: 300,
              child: const Image(
                  image: NetworkImage(
                      'https://cdn.theatlantic.com/thumbor/FRL79ull_C3hmBDa4Hd5gltAHiQ=/0x110:4164x2452/1440x810/media/img/2015/09/30/BOB_Boxer_Peanuts_Opener_HP/original.jpg')),
            ),
            Positioned(
                child: Container(
              height: 80,
              width: 80,
              decoration: const BoxDecoration(
                  color: Colors.green,
                  shape: BoxShape.circle,
                  image: DecorationImage(
                      fit: BoxFit.cover,
                      image: NetworkImage(
                          'https://static.wixstatic.com/media/449abe_7b15686b2118476da4a733a7861dd772~mv2.jpg/v1/fill/w_499,h_499,al_c,q_80,usm_0.66_1.00_0.01,enc_auto/sn-color.jpg'))),
            ))
          ],
        ),
      ),
    );
  }
}
