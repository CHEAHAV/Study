import 'package:flutter/material.dart';

class Detail extends StatelessWidget {
  const Detail({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        leading: const Icon(
          Icons.home,
          color: Colors.white,
        ),
        centerTitle: true,
        title: const Text("Detail",
            style: TextStyle(color: Colors.white, fontFamily: 'Cafe')),
        actions: [
          TextButton(
              onPressed: () => Navigator.pushNamed(context, '/shop'),
              child: const Text("Back",
                  style: TextStyle(
                      color: Colors.white, fontWeight: FontWeight.bold)))
        ],
      ),
    );
  }
}
