import 'package:firebase/feature/authentication/sign_in.dart';
import 'package:firebase/feature/authentication/sign_up.dart';
import 'package:firebase/feature/shop/detail.dart';
import 'package:firebase/feature/shop/form.dart';
import 'package:firebase/feature/shop/shop.dart';
import 'package:firebase/firebase_options.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:flutter/material.dart';
import 'package:get/get.dart';

void main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await Firebase.initializeApp(
    options: DefaultFirebaseOptions.currentPlatform,
  );
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return GetMaterialApp(
      title: "Fluter Demo",
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        primaryColor: Colors.indigo,
        useMaterial3: true,
        fontFamily: "School",
        appBarTheme: const AppBarTheme(
          
          backgroundColor: Colors.indigo,
        ),
      ),
      home: SignInScreen(),
      routes: {
        '/signin': (context) => SignInScreen(),
        '/signup': (context) => SignUpScreen(),
        '/shop': (context) => Shop(),
        '/detail': (context) => const Detail(),
        '/form': (context) => const FormProduct(),
      },
    );
  }
}
