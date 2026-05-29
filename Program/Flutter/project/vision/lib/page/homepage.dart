import 'package:flutter/material.dart';
import 'package:vision/chats/presentation/chat_page.dart';

class HomePage extends StatefulWidget {
  const HomePage({super.key});

  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text(
          "V I S I O N",
          style: TextStyle(
            fontWeight: FontWeight.bold,
            fontSize: 32,
            color: Colors.grey[500],
          ),
        ),
        centerTitle: true,
        backgroundColor: Colors.cyan[100],
      ),
      body: CahtPage(),
    );
  }
}
