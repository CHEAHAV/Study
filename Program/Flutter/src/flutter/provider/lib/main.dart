import 'package:flutter/material.dart';
import 'package:provider/views/first_screen.dart';
void main(List<String> args) {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MultiProvider(
      providers: [
        ChangeNotifierProvider(create: (context) => Counter()),
      ],
      child: const MaterialApp(
        home: FirstScreen(),
      ),
    );
  }
}
