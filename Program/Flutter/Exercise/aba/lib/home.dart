import 'package:aba/amount.dart';
import 'package:aba/discoveries.dart';
import 'package:aba/favorites.dart';
import 'package:aba/funtion.dart';
import 'package:aba/government.dart';
import 'package:aba/profile.dart';
import 'package:aba/service.dart';
import 'package:aba/slide.dart';
import 'package:aba/view_all.dart';
import 'package:flutter/material.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  final mystyle =
      TextStyle(fontSize: 16, fontWeight: FontWeight.bold, color: Colors.white);
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      extendBodyBehindAppBar:
          true, // Allows the body to extend behind the AppBar
      appBar: AppBar(
        backgroundColor: Colors.transparent, // Make AppBar transparent
        elevation: 0, // Remove shadow
        actions: [
          IconButton(
              onPressed: () {},
              icon: Icon(
                Icons.chat,
                color: Colors.white,
              )),
          IconButton(
              onPressed: () {},
              icon: Icon(
                Icons.notification_add,
                color: Colors.white,
              )),
          IconButton(
              onPressed: () {},
              icon: Icon(
                Icons.qr_code,
                color: Colors.white,
              )),
        ],
      ),
      body: Stack(
        children: [
          /// Background Image
          Positioned.fill(
            child: Image.asset(
              'assets/images/home.jpg',
              fit: BoxFit.cover,
            ),
          ),

          /// Foreground Content
          SafeArea(
            child: SingleChildScrollView(
              child: Column(
                mainAxisSize:
                    MainAxisSize.min, //Allows content to wrap properly
                children: [
                  Profile(),
                  SizedBox(height: 20),
                  Amount(),
                  SizedBox(height: 20),
                  Funtion(),
                  SizedBox(height: 25),
                  Container(
                    margin: EdgeInsets.only(left: 10),
                    child: Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        Text(
                          'News & Promotions',
                          style: mystyle,
                        ),
                        ViewAll(mystyle: mystyle),
                      ],
                    ),
                  ),
                  SizedBox(
                    height: 20,
                  ),
                  Slide(),
                  SizedBox(
                    height: 20,
                  ),
                  Container(
                    margin: EdgeInsets.only(left: 10),
                    child: Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        Text(
                          'Favorites',
                          style: mystyle,
                        ),
                      ],
                    ),
                  ),
                  SizedBox(height: 20),
                  Favorites(),
                  SizedBox(height: 20),
                  Container(
                    margin: EdgeInsets.only(left: 10),
                    child: Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        Text(
                          'Explore Service',
                          style: mystyle,
                        ),
                        ViewAll(mystyle: mystyle),
                      ],
                    ),
                  ),
                  SizedBox(
                    height: 20,
                  ),
                  Service(),
                  SizedBox(height: 25),
                  Container(
                    margin: EdgeInsets.only(left: 10),
                    child: Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        Text(
                          'Government Service',
                          style: mystyle,
                        ),
                        ViewAll(mystyle: mystyle),
                      ],
                    ),
                  ),
                  SizedBox(height: 20),
                  Government(),
                  SizedBox(height: 25),
                  Container(
                    margin: EdgeInsets.only(left: 10),
                    child: Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        Text(
                          'Discoveries',
                          style: mystyle,
                        ),
                      ],
                    ),
                  ),
                  SizedBox(height: 20),
                  Discoveries(),
                  SizedBox(height: 25),
                  Container(
                    width: 130,
                    height: 30,
                    decoration: BoxDecoration(
                      color: Colors.white,
                      borderRadius: BorderRadius.circular(20),
                    ),
                    child: Center(
                      child: Text('Edite Home'),
                    ),
                  ),
                  SizedBox(height: 25),
                ],
              ),
            ),
          ),
        ],
      ),
    );
  }
}
