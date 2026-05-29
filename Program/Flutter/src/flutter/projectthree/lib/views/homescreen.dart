import 'package:flutter/material.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      drawer: const Drawer(),
      appBar: AppBar(
        leading: const Icon(Icons.menu),
        title: const Text(
          'Zendo',
          style: TextStyle(
            fontFamily: '',
            fontSize: 20,
            fontWeight: FontWeight.bold,
          ),
        ),
        actions: const [
          Icon(
            Icons.search,
            size: 25,
          ),
          SizedBox(
            width: 20,
          ),
          Icon(
            Icons.notification_add,
            size: 25,
          ),
          SizedBox(
            width: 20,
          ),
          Icon(
            Icons.favorite,
            size: 25,
          ),
          SizedBox(
            width: 20,
          ),
          Icon(
            Icons.settings,
            size: 25,
          ),
          SizedBox(
            width: 20,
          ),
          Text(
            'Login',
            style: TextStyle(
              fontFamily: '',
              fontSize: 20,
              fontWeight: FontWeight.bold,
            ),
          ),
          SizedBox(
            width: 20,
          ),
        ],
      ),
      body: SingleChildScrollView(
        child: Column(
          children: [
            Container(
              height: 50,
              width: double.infinity,
              color: Colors.amber,
              child: const Padding(
                padding: EdgeInsets.symmetric(horizontal: 20, vertical: 10),
                child: Text(
                  '1st Purchase  25% Off All Items.',
                  style: TextStyle(
                    fontFamily: '',
                    fontSize: 20,
                  ),
                ),
              ),
            ),
            Container(
              height: 250,
              width: double.infinity,
              color: Colors.blue,
            ),
          ],
        ),
      ),
    );
  }
}
