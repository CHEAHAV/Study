import 'package:flutter/material.dart';
import 'package:lab_1/styles/text_style.dart';

class MyDrawerTile extends StatelessWidget {
  final String text;
  final IconData icon;
  final Function()? onTap;
  final Widget? trailing;
  const MyDrawerTile({
    super.key,
    required this.text,
    required this.icon,
    required this.onTap,
    this.trailing,
  });

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.only(left: 16),
      child: ListTile(
        title: Text(
          text,
          style: simpleText.copyWith(
            color: Theme.of(context).colorScheme.inversePrimary,
          ),
        ),
        leading: Icon(
          icon,
          color: Theme.of(context).colorScheme.inversePrimary,
          size: 24,
        ),
        onTap: onTap,
        trailing: trailing,
      ),
    );
  }
}