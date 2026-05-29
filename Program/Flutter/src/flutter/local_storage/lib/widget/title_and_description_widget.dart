import 'package:flutter/material.dart';

class TitleAndDescriptionsWidget extends StatelessWidget {
  const TitleAndDescriptionsWidget(
      {super.key, required this.title, required this.decription});

  final String title;
  final String decription;

  @override
  Widget build(BuildContext context) {
    return Column(
      mainAxisAlignment: MainAxisAlignment.center,
      crossAxisAlignment: CrossAxisAlignment.center,
      children: [
        Text(
          title,
          style: const TextStyle(
            fontSize: 36,
            color: Colors.black,
            fontWeight: FontWeight.bold,
          ),
        ),
        Text(
          decription,
          style: TextStyle(
            fontSize: 16,
            color: Colors.grey.shade800,
          ),
        ),
      ],
    );
  }
}
