import 'package:flutter/material.dart';
import 'package:lab_1/drawers/my_drawer_tile.dart';
import 'package:lab_1/pages/setting_page.dart';

class MyDrawer extends StatefulWidget {
  const MyDrawer({super.key});

  @override
  State<MyDrawer> createState() => _MyDrawerState();
}

class _MyDrawerState extends State<MyDrawer> {
  @override
  Widget build(BuildContext context) {
    return Drawer(
      backgroundColor: Theme.of(context).colorScheme.surface,
      child: Column(
        children: [
          // app logo
          Padding(
            padding: const EdgeInsets.only(top: 80),
            child: Container(
              height: 150,
              width: 150,
              decoration: BoxDecoration(shape: BoxShape.circle),
              child: ClipOval(
                child: Image.asset("assets/images/nin1.png", fit: BoxFit.cover),
              ),
            ),
          ),
          Padding(
            padding: const EdgeInsets.all(20),
            child: Divider(color: Theme.of(context).colorScheme.secondary),
          ),

          MyDrawerTile(
            text: "P R O F I L E",
            icon: Icons.person,
            onTap: () {},
            trailing: Text("1", style: TextStyle(color: Colors.red)),
          ),
          SizedBox(height: 10),
          MyDrawerTile(
            text: "O R D E R S",
            icon: Icons.card_giftcard_sharp,
            onTap: () {},
            trailing: Text("1", style: TextStyle(color: Colors.red)),
          ),
          SizedBox(height: 10),
          MyDrawerTile(
            text: "P A Y M E N T",
            icon: Icons.payment,
            onTap: () {},
            trailing: Text("1", style: TextStyle(color: Colors.red)),
          ),
          SizedBox(height: 10),
          // settings list tile
          MyDrawerTile(
            text: "S E T T I N G S",
            icon: Icons.settings,
            onTap: () {
              Navigator.push(
                context,
                MaterialPageRoute(
                  builder: (context) {
                    return const SettingPage();
                  },
                ),
              );
            },
          ),
          Spacer(),
          // logout list tile
          SizedBox(height: 30),
        ],
      ),
    );
  }
}
