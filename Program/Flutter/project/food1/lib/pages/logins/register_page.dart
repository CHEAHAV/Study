import 'package:firebase_auth/firebase_auth.dart';
import 'package:flutter/material.dart';
import 'package:food1/components/my_text_field.dart';
import 'package:food1/components/mybutton.dart';
import 'package:food1/components/square_tile.dart';
import 'package:food1/services/authentication/auth_google.dart';
import 'package:food1/services/authentication/auth_service.dart';
import 'package:food1/services/database/firestore.dart';
import 'package:food1/styles/app_styles.dart';

class RegisterPage extends StatefulWidget {
  final Function()? onTap;
  const RegisterPage({super.key, required this.onTap});

  @override
  State<RegisterPage> createState() => _RegisterPageState();
}

class _RegisterPageState extends State<RegisterPage> {
  // Global key for the form
  final _formKey = GlobalKey<FormState>();

  // controller
  final userController = TextEditingController();
  final emailController = TextEditingController();
  final passwordController = TextEditingController();
  final confirmPasswordController = TextEditingController();

  // hint password
  bool obscreTextpassword = true;
  void password() {
    setState(() {
      obscreTextpassword = !obscreTextpassword;
    });
  }
  void confirmpassword() {
    setState(() {
      obscreTextpassword = !obscreTextpassword;
    });
  }

  // get auth service
  var authService = AuthService();
  // get access to database
  FirestoreService db = FirestoreService();

  @override
  void dispose() {
    userController.dispose();
    emailController.dispose();
    passwordController.dispose();
    confirmPasswordController.dispose();
    super.dispose();
  }

  // register method (CLEANED UP)
  void registerUser(BuildContext context) async {
    if (!_formKey.currentState!.validate()) {
      return;
    }

    // Check password confirmation early
    if (!passwordConfirmed()) {
      return;
    }

    //Show loading circle and prevent dismissal
    showDialog(
      context: context,
      barrierDismissible: false,
      builder: (context) {
        return const Center(child: CircularProgressIndicator());
      },
    );

    // authentication user
    try {
      // create user and capture result
      UserCredential userCredential = await authService
          .createUserWithEmailAndPassword(
            emailController.text.trim(),
            passwordController.text.trim(),
          );

      // get user id
      String uid = userCredential.user!.uid;

      // add user detail
      await db.addUserDetail(
        uid,
        userController.text.trim(),
        emailController.text.trim(),
        passwordController.text.trim(),
      );

      // demiss loading dialog on success
      if (context.mounted) {
        Navigator.pop(context);
        //navigate on success
        Navigator.pushNamed(context, '/bottomNav');
      }
    } on FirebaseAuthException catch (e) {
      throw Exception(e.code);
    }
  }

  // confirm password
  bool passwordConfirmed() {
    return passwordController.text.trim() ==
        confirmPasswordController.text.trim();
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
  Widget build(BuildContext context) {
    return Scaffold(
      body: SingleChildScrollView(
        child: Form(
          key: _formKey,
          child: Stack(
            children: [
              Container(
                width: MediaQuery.of(context).size.width,
                height: MediaQuery.of(context).size.height / 2,
                decoration: BoxDecoration(
                  gradient: LinearGradient(
                    begin: Alignment.topLeft,
                    end: Alignment.bottomRight,
                    colors: [Colors.red, Colors.deepOrange],
                  ),
                ),
              ),
              Container(
                margin: EdgeInsets.only(
                  top: MediaQuery.of(context).size.height / 2.5,
                ),
                height: MediaQuery.of(context).size.height / 2,
                width: MediaQuery.of(context).size.width,
                decoration: BoxDecoration(
                  color: Colors.white,
                  borderRadius: BorderRadius.only(
                    topLeft: Radius.circular(30),
                    topRight: Radius.circular(30),
                  ),
                ),
              ),
              Container(
                margin: EdgeInsets.only(top: 70),
                child: Column(
                  children: [
                    Center(
                      child: Icon(
                        Icons.fastfood_outlined,
                        size: 70,
                        color: Colors.white,
                      ),
                    ),
                    SizedBox(height: 30),
                    Material(
                      elevation: 5,
                      borderRadius: BorderRadius.circular(20),
                      child: Container(
                        padding: EdgeInsets.all(20),
                        width: MediaQuery.of(context).size.width / 1.2,
                        decoration: BoxDecoration(
                          borderRadius: BorderRadius.circular(20),
                          color: Colors.white,
                        ),
                        child: Column(
                          mainAxisSize: MainAxisSize.min,
                          children: [
                            Text(
                              "Welcome",
                              style: AppStyles.headLineTextStyle(),
                            ),
                            SizedBox(height: 20),
                            MyTextField(
                              controller: userController,
                              prefixIcon: Icon(Icons.person),
                              labelText: "User",
                              obscreText: false,
                              validator: (value) {
                                if (value == null || value.isEmpty) {
                                  return 'Please enter your Username.';
                                }
                                return null;
                              },
                            ),
                            // email
                            const SizedBox(height: 10),
                            MyTextField(
                              controller: emailController,
                              prefixIcon: Icon(Icons.email_outlined),
                              labelText: "Email",
                              obscreText: false,
                              validator: (value) {
                                if (value == null || value.isEmpty) {
                                  return 'Please enter your email.';
                                }
                                // Simple email format check
                                if (!RegExp(r'\S+@gmail.com').hasMatch(value)) {
                                  return 'Please enter a valid email address.';
                                }
                                return null;
                              },
                            ),

                            // password
                            const SizedBox(height: 10),
                            MyTextField(
                              controller: passwordController,
                              prefixIcon: Icon(Icons.password_outlined),
                              labelText: "Password",
                              obscreText: obscreTextpassword,
                              validator: (value) {
                                if (value == null || value.isEmpty) {
                                  return 'Please enter a password.';
                                }
                                if (value.length < 6) {
                                  return 'Password must be at least 6 characters.';
                                }
                                return null;
                              },
                              suffixIcon: IconButton(
                                onPressed: password,
                                icon: obscreTextpassword
                                    ? const Icon(Icons.visibility_off)
                                    : const Icon(Icons.visibility),
                                color: Colors.grey[500],
                              ),
                            ),

                            // comfirm password
                            const SizedBox(height: 10),
                            MyTextField(
                              controller: confirmPasswordController,
                              prefixIcon: Icon(Icons.password_outlined),
                              labelText: "Confirm Password",
                              obscreText: obscreTextpassword,
                              validator: (value) {
                                if (value == null || value.isEmpty) {
                                  return 'Please confirm your password.';
                                }
                                if (value != passwordController.text) {
                                  return 'Password and Confirm password must be matching.';
                                }
                                return null;
                              },
                              suffixIcon: IconButton(
                                onPressed: confirmpassword,
                                icon: obscreTextpassword
                                    ? const Icon(Icons.visibility_off)
                                    : const Icon(Icons.visibility),
                                color: Colors.grey[500],
                              ),
                            ),
                            SizedBox(height: 10),
                            MyButton(
                              onTap: () {
                                registerUser(context);
                              },
                              text: "Sign UP".toUpperCase(),
                              isLoading: false,
                            ),
                          ],
                        ),
                      ),
                    ),
                    SizedBox(height: 30),
                    Padding(
                      padding: const EdgeInsets.symmetric(horizontal: 35),
                      child: Row(
                        children: [
                          Expanded(
                            child: Divider(
                              thickness: 0.7,
                              color: Colors.grey[800],
                            ),
                          ),
                          Text(
                            "Or Continue with",
                            style: AppStyles.simpleTextStyle().copyWith(
                              fontSize: 16,
                            ),
                          ),
                          Expanded(
                            child: Divider(
                              thickness: 0.7,
                              color: Colors.grey[800],
                            ),
                          ),
                        ],
                      ),
                    ),
                    SizedBox(height: 20),
                    Row(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        SquareTile(
                          onTap: signInWithGoogle,
                          imagePath: 'assets/images/logins/google.png',
                        ),
                        SizedBox(width: 20),
                        SquareTile(
                          onTap: () {},
                          imagePath: 'assets/images/logins/apple.png',
                        ),
                      ],
                    ),
                    SizedBox(height: 30),
                    Row(
                      mainAxisAlignment: MainAxisAlignment.center,
                      children: [
                        Text(
                          "Already have account?",
                          style: AppStyles.simpleboolTextStyle(),
                        ),
                        SizedBox(width: 5),
                        GestureDetector(
                          onTap: widget.onTap,
                          child: Text(
                            "Login",
                            style: AppStyles.simpleTextStyle().copyWith(
                              color: Colors.deepOrange,
                            ),
                          ),
                        ),
                      ],
                    ),
                    SizedBox(height: 50),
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
