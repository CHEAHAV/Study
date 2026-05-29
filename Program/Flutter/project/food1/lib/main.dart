import 'package:firebase_core/firebase_core.dart';
import 'package:flutter/material.dart';
import 'package:food1/firebase_options.dart';
import 'package:food1/navigations/bottomnav.dart';
import 'package:food1/pages/logins/forget_password_page.dart';
import 'package:food1/pages/logins/login_page.dart';
import 'package:food1/pages/logins/onboard.dart';
import 'package:food1/pages/logins/register_page.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  await Firebase.initializeApp(options: DefaultFirebaseOptions.currentPlatform);
  runApp(MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      home: OnBoard(),
      debugShowCheckedModeBanner: false,
      routes: {
        '/login_page': (context) => LoginPage(
          onTap: () {
            Navigator.pushNamed(context, '/register_page');
          },
        ),
        '/register_page': (context) => RegisterPage(
          onTap: () {
            Navigator.pop(context);
          },
        ),
        '/bottomNav': (context) => BottomNav(),
        '/forgotPassword_page': (context) => ForgotPasswordPage(),
      },
    );
  }
}
