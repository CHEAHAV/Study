import 'dart:developer';

import 'package:firebase/feature/controllers/user_controllers.dart';
import 'package:flutter/material.dart';
import 'package:get/get.dart';

class SignUpScreen extends StatelessWidget {
  SignUpScreen({super.key});
  final emailCtr = TextEditingController();
  final passCtr = TextEditingController();
  final controller = Get.put(UserContoller());
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        centerTitle: true,
        title: const Text(
          "Sign up",
          style: TextStyle(
              fontFamily: 'Cafe',
              fontSize: 25,
              color: Colors.white,
              fontWeight: FontWeight.bold),
        ),
        automaticallyImplyLeading: false,
      ),
      body: Center(
        child: Padding(
          padding: const EdgeInsets.symmetric(horizontal: 16),
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              // Logo
              const Spacer(),
              Image.asset(
                'assets/images/Store.png',
                width: double.infinity,
                height: 150,
                fit: BoxFit.contain,
                color: Theme.of(context).primaryColor,
              ),
              const Text(
                'Sign Up',
                style: TextStyle(
                    fontFamily: "Cafe",
                    fontSize: 26,
                    fontWeight: FontWeight.bold),
              ),
              const SizedBox(height: 16),
              const Text(
                'Please enter your email and password to sign up.',
                style: TextStyle(fontSize: 16),
              ),
              // form
              const SizedBox(height: 26),
              TextField(
                controller: controller.emailCtr,
                decoration: InputDecoration(
                  prefixIcon: const Icon(Icons.email_outlined),
                  hintText: 'Gmail',
                  border: OutlineInputBorder(
                    borderRadius: BorderRadius.circular(16),
                    borderSide: const BorderSide(color: Colors.grey),
                  ),
                ),
              ),
              const SizedBox(height: 16),
              TextField(
                controller: controller.passCtr,
                obscureText: true,
                decoration: InputDecoration(
                  prefixIcon: const Icon(Icons.lock_clock_outlined),
                  hintText: 'Password',
                  border: OutlineInputBorder(
                    borderRadius: BorderRadius.circular(16),
                    borderSide: const BorderSide(color: Colors.grey),
                  ),
                ),
              ),
              const SizedBox(height: 26),
              // button
              MaterialButton(
                minWidth: double.infinity,
                height: 50,
                color: Theme.of(context).primaryColor,
                onPressed: () {
                  controller.signUp(context).whenComplete(() => log("success"));
                },
                child: const Text(
                  'SIGN UP',
                  style: TextStyle(
                      fontFamily: 'school',
                      fontSize: 18,
                      fontWeight: FontWeight.bold,
                      color: Colors.white),
                ),
              ),
              Row(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  const Text(
                    'Do you have an account ?',
                    style: TextStyle(fontSize: 16),
                  ),
                  TextButton(
                    onPressed: () => Navigator.pushNamed(context, '/signin')
                        .whenComplete(() {
                      passCtr.text = "";
                      emailCtr.text = "";
                      log("Delect success");
                    }),
                    child: const Text(
                      'Sign In',
                      style: TextStyle(fontSize: 16),
                    ),
                  ),
                ],
              ),
              const Spacer(),
              const Spacer(),
            ],
          ),
        ),
      ),
    );
  }
}
