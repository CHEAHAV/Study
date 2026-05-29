import 'package:flutter/material.dart';

class Bottomnavigatorcompanets extends StatelessWidget {
  const Bottomnavigatorcompanets({super.key});

  @override
  Widget build(BuildContext context) {
    return BottomNavigationBar(
      backgroundColor: Colors.grey[200],
      selectedItemColor: Colors.green,
      type: BottomNavigationBarType.fixed,
      items: [
        BottomNavigationBarItem(
            icon: Image.asset(
              height: 25,
              'lib/asset/icon/home.png',
              color: Colors.green,
            ),
            label: 'Home'),
        BottomNavigationBarItem(
            icon: Image.asset(
              height: 25,
              'lib/asset/icon/search.png',
            ),
            label: 'Home'),
        BottomNavigationBarItem(
            icon: Image.asset(
              height: 25,
              'lib/asset/icon/heart.png',
            ),
            label: 'Favorites'),
        BottomNavigationBarItem(
            icon: Image.asset(
              height: 25,
              'lib/asset/icon/user.png',
            ),
            label: 'Profile'),
      ],
    );
  }
}
