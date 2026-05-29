import 'package:flutter/material.dart';

class Profile extends StatelessWidget {
  const Profile({
    super.key,
  });

  @override
  Widget build(BuildContext context) {
    return ListTile(
      leading: CircleAvatar(
        radius: 28,
        backgroundColor: Colors.white,
        child: CircleAvatar(
          radius: 26,
          backgroundImage: AssetImage('assets/images/hav.jpeg'),
        ),
      ),
      title: Text(
        'Hello, Cheahav!',
        style: TextStyle(
            fontSize: 24, fontWeight: FontWeight.bold, color: Colors.white),
      ),
      subtitle: Row(
        children: [
          Text(
            'View Profile',
            style: TextStyle(fontSize: 16, color: Colors.white),
          ),
          Icon(
            Icons.chevron_right,
            color: Colors.white,
          ),
        ],
      ),
    );
  }
}
