import 'dart:developer';

import 'package:firebase/feature/controllers/user_controllers.dart';
import 'package:flutter/material.dart';
import 'package:get/get.dart';

class SignInScreen extends StatelessWidget {
  SignInScreen({super.key});
  final emailCtr = TextEditingController();
  final passCtr = TextEditingController();
  final controller = Get.put(UserContoller());
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        centerTitle: true,
        title: const Text(
          "sign in",
          style: TextStyle(
              fontFamily: 'Cafe',
              fontSize: 25,
              fontWeight: FontWeight.bold,
              color: Colors.white),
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
                'Sign In',
                style: TextStyle(
                    fontFamily: 'Cafe',
                    fontSize: 26,
                    fontWeight: FontWeight.bold),
              ),
              const SizedBox(height: 16),
              const Text(
                'Please Enter your gmail and password to sign in',
                style: TextStyle(
                  fontSize: 18,
                ),
              ),
              // Form
              const SizedBox(height: 26),
              TextField(
                controller: controller.emailCtr,
                decoration: InputDecoration(
                    prefixIcon: const Icon(Icons.email_outlined),
                    hintText: "Email",
                    border: OutlineInputBorder(
                      borderRadius: BorderRadius.circular(16),
                      borderSide: const BorderSide(color: Colors.grey),
                    )),
              ),
              const SizedBox(height: 16),
              TextField(
                controller: controller.passCtr,
                obscureText: true,
                decoration: InputDecoration(
                  prefixIcon: const Icon(Icons.lock_clock_sharp),
                  hintText: 'Password',
                  border: OutlineInputBorder(
                    borderRadius: BorderRadius.circular(16),
                    borderSide: const BorderSide(color: Colors.grey),
                  ),
                ),
              ),
              // Button
              const SizedBox(
                height: 20,
              ),
              MaterialButton(
                minWidth: double.infinity,
                height: 50,
                color: Theme.of(context).primaryColor,
                onPressed: () => controller.signIn(
                  context,
                ),
                child: const Text(
                  'SIGN IN',
                  style: TextStyle(
                    fontFamily: 'school',
                    fontSize: 18,
                    color: Colors.white,
                    fontWeight: FontWeight.bold,
                  ),
                ),
              ),
              Row(mainAxisAlignment: MainAxisAlignment.center, children: [
                const Text(
                  "Do you have an account ?",
                  style: TextStyle(fontSize: 16),
                ),
                TextButton(
                    onPressed: () => Navigator.pushNamed(context, '/signup')
                            .whenComplete(() {
                          passCtr.text = "";
                          emailCtr.text = "";
                          log("Delect success");
                        }),
                    child: const Text(
                      "Sign Up",
                      style: TextStyle(fontSize: 16),
                    ))
              ]),
              const Spacer(),
              const Spacer(),
            ],
          ),
        ),
      ),
    );
  }
}
