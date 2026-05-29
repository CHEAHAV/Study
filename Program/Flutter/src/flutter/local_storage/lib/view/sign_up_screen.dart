import 'package:flutter/material.dart';
import 'package:local_storage/widget/title_and_description_widget.dart';

class SignUpScreen extends StatelessWidget {
  const SignUpScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        backgroundColor: Colors.blue,
      ),
      body: const SingleChildScrollView(
        child: Padding(
          padding: EdgeInsets.symmetric(horizontal: 16),
          child: Column(
            children: [
              // title and descriptions
              TitleAndDescriptionsWidget(
                  title: "Hello",
                  decription:
                      "Please enter your email or username and password to create your acounts"),
              // gmail or username
              // password
              // buttons create
            ],
          ),
        ),
      ),
    );
  }
}
