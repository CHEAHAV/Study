import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import 'package:food1/components/my_text_field.dart';
import 'package:food1/components/mybutton.dart';
import 'package:food1/components/square_tile.dart';
import 'package:food1/services/authentication/auth_google.dart';
import 'package:food1/services/authentication/auth_service.dart';
import 'package:food1/styles/app_styles.dart';

class LoginPage extends StatefulWidget {
  final Function()? onTap;
  const LoginPage({super.key, required this.onTap});

  @override
  State<LoginPage> createState() => _LoginPageState();
}

class _LoginPageState extends State<LoginPage> {
  // form key
  final _formKey = GlobalKey<FormState>();
  // instance of auth service
  var authService = AuthService();

  // controllers
  final TextEditingController emailController = TextEditingController();
  final TextEditingController passwordController = TextEditingController();

  // hide/show password
  bool passwordObscured = true;

  void togglePassword() {
    setState(() {
      passwordObscured = !passwordObscured;
    });
  }

  void signUserIn(BuildContext context) async {
    if (!_formKey.currentState!.validate()) {
      return;
    }

    showDialog(
      context: context,
      barrierDismissible: false,
      builder: (context) {
        return Center(child: CircularProgressIndicator());
      },
    );

    try {
      await authService.signinWithEmailAndPassword(
        emailController.text,
        passwordController.text,
      );

      if (context.mounted) {
        Navigator.pop(context);
        Navigator.pushNamed(context, '/bottomNav');
      }
    } on FirebaseAuthException catch (e) {
      // Handle specific Firebase auth errors
      if (context.mounted) {
        Navigator.pop(context);
        String errorMessage = 'An error occurred';

        if (e.code == 'user-not-found') {
          errorMessage = 'No user found for that email.';
        } else if (e.code == 'wrong-password') {
          errorMessage = 'Wrong password provided.';
        } else if (e.code == 'invalid-email') {
          errorMessage = 'Invalid email address.';
        } else if (e.code == 'user-disabled') {
          errorMessage = 'This user has been disabled.';
        } else if (e.code == 'too-many-requests') {
          errorMessage = 'Too many attempts. Please try again later.';
        }

        showErrorMessage(errorMessage);
      }
    } catch (e) {
      if (context.mounted) {
        Navigator.pop(context);
        showErrorMessage('An unexpected error occurred');
      }
    }
  }

  // ERROR DIALOG
  void showErrorMessage(String message) {
    showDialog(
      context: context,
      builder: (_) => AlertDialog(
        backgroundColor: Colors.white,
        title: const Text("Login Error", style: TextStyle(color: Colors.black)),
        content: Text(message, style: TextStyle(color: Colors.grey)),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context),
            child: const Text('OK'),
          ),
        ],
      ),
    );
  }

  // Signin with google account
  Future<void> signInWithGoogle() async {
    final auth = AuthGoogle();
    await auth.initialize(); // Ensure initialized (from Authentication class)
    final user = await auth.signInWithGoogle();
    if (user != null && mounted) {
      // Success: Navigate or update UI
      ScaffoldMessenger.of(
        context,
      ).showSnackBar(const SnackBar(content: Text('Signed in with Google!')));
    }
  }

  @override
  void dispose() {
    emailController.dispose();
    passwordController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SingleChildScrollView(
        child: Form(
          key: _formKey,
          child: Stack(
            children: [
              // TOP GRADIENT
              Container(
                width: MediaQuery.of(context).size.width,
                height: MediaQuery.of(context).size.height / 2,
                decoration: const BoxDecoration(
                  gradient: LinearGradient(
                    begin: Alignment.topLeft,
                    end: Alignment.bottomRight,
                    colors: [Colors.red, Colors.deepOrange],
                  ),
                ),
              ),

              // WHITE CONTAINER
              Container(
                margin: EdgeInsets.only(
                  top: MediaQuery.of(context).size.height / 2.5,
                ),
                height: MediaQuery.of(context).size.height / 2,
                width: MediaQuery.of(context).size.width,
                decoration: const BoxDecoration(
                  color: Colors.white,
                  borderRadius: BorderRadius.only(
                    topLeft: Radius.circular(30),
                    topRight: Radius.circular(30),
                  ),
                ),
              ),

              // CONTENT
              Container(
                margin: const EdgeInsets.only(top: 70),
                child: Column(
                  children: [
                    const Icon(
                      Icons.fastfood_outlined,
                      size: 70,
                      color: Colors.white,
                    ),
                    const SizedBox(height: 30),

                    // CARD
                    Material(
                      elevation: 5,
                      borderRadius: BorderRadius.circular(20),
                      child: Container(
                        padding: const EdgeInsets.all(20),
                        width: MediaQuery.of(context).size.width / 1.2,
                        decoration: BoxDecoration(
                          borderRadius: BorderRadius.circular(20),
                          color: Colors.white,
                        ),
                        child: Column(
                          mainAxisSize: MainAxisSize.min,
                          children: [
                            Text(
                              "Welcome back",
                              style: AppStyles.headLineTextStyle(),
                            ),
                            const SizedBox(height: 20),

                            // EMAIL
                            MyTextField(
                              controller: emailController,
                              prefixIcon: const Icon(
                                Icons.email_outlined,
                                size: 40,
                              ),
                              labelText: 'Email',
                              obscreText: false,
                              validator: (value) {
                                if (value == null || value.isEmpty) {
                                  return 'Please enter your email.';
                                }
                                if (!RegExp(r'\S+@\S+\.\S+').hasMatch(value)) {
                                  return 'Enter a valid email address.';
                                }
                                return null;
                              },
                            ),

                            const SizedBox(height: 20),

                            // PASSWORD
                            MyTextField(
                              controller: passwordController,
                              prefixIcon: const Icon(
                                Icons.password_outlined,
                                size: 40,
                              ),
                              labelText: 'Password',
                              obscreText: passwordObscured,
                              suffixIcon: IconButton(
                                onPressed: togglePassword,
                                icon: Icon(
                                  passwordObscured
                                      ? Icons.visibility_off
                                      : Icons.visibility,
                                  color: Colors.grey,
                                ),
                              ),
                              validator: (value) {
                                if (value == null || value.isEmpty) {
                                  return 'Please enter your password.';
                                }
                                if (value.length < 6) {
                                  return 'Password must be at least 6 characters.';
                                }
                                return null;
                              },
                            ),

                            const SizedBox(height: 10),

                            Row(
                              mainAxisAlignment: MainAxisAlignment.end,
                              children: [
                                GestureDetector(
                                  onTap: () => Navigator.pushNamed(
                                    context,
                                    "/forgotPassword_page",
                                  ),
                                  child: Text(
                                    "Forget Password?",
                                    style: AppStyles.simpleTextStyle(),
                                  ),
                                ),
                              ],
                            ),

                            const SizedBox(height: 20),

                            // SIGN IN BUTTON
                            MyButton(
                              onTap: () {
                                signUserIn(context);
                              },
                              text: "SIGN IN",
                              isLoading: false,
                            ),
                          ],
                        ),
                      ),
                    ),

                    const SizedBox(height: 30),

                    // DIVIDER
                    Padding(
                      padding: const EdgeInsets.symmetric(horizontal: 35),
                      child: Row(
                        children: [
                          Expanded(child: Divider(color: Colors.grey[800])),
                          Text(
                            " Or Continue with ",
                            style: AppStyles.simpleTextStyle(),
                          ),
                          Expanded(child: Divider(color: Colors.grey[800])),
                        ],
                      ),
                    ),

                    const SizedBox(height: 20),

                    // SOCIAL LOGIN
                    Row(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        SquareTile(
                          onTap: signInWithGoogle,
                          imagePath: 'assets/images/logins/google.png',
                        ),
                        const SizedBox(width: 20),
                        SquareTile(
                          onTap: () {},
                          imagePath: 'assets/images/logins/apple.png',
                        ),
                      ],
                    ),

                    const SizedBox(height: 30),

                    // REGISTER
                    Row(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        Text(
                          "Do you have an account?",
                          style: AppStyles.simpleboolTextStyle(),
                        ),
                        const SizedBox(width: 5),
                        GestureDetector(
                          onTap: widget.onTap,
                          child: Text(
                            "Register",
                            style: AppStyles.simpleTextStyle().copyWith(
                              color: Colors.deepOrange,
                            ),
                          ),
                        ),
                      ],
                    ),
                  ],
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
