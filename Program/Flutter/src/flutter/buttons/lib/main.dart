import 'package:flutter/cupertino.dart';
import 'package:flutter/material.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatefulWidget {
  const MyApp({super.key});

  @override
  State<MyApp> createState() => _MyAppState();
}

class _MyAppState extends State<MyApp> {
  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      home: HomeScreen(),
    );
  }
}

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  String? txt;
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      drawer: const Drawer(),
      appBar: AppBar(
        backgroundColor: Colors.blue,
      ),
      body: SizedBox(
        width: double.infinity,
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.center,
          children: [
            MaterialButton(
              color: Colors.green,
              onPressed: () {},
              child: const Text('Click Me'),
            ),
            ElevatedButton(
              onPressed: () {},
              child: const Text('Click Me'),
            ),
            CupertinoButton(
              color: Colors.red,
              child: const Text('Click Me'),
              onPressed: () {
                setState(() {
                  txt = "Hello";
                });
              },
            ),
            TextButton(
              onPressed: () {},
              child: const Text('Click Me'),
            ),
            GestureDetector(
              onTap: () {},
              child: Container(
                width: 200,
                height: 60,
                color: Colors.yellow,
                alignment: Alignment.center,
                child: Text(txt ?? "Hi"),
              ),
            )
          ],
        ),
      ),
    );
  }
}
