import 'package:flutter/material.dart';

class ViewAll extends StatelessWidget {
  const ViewAll({
    super.key,
    required this.mystyle,
  });

  final TextStyle mystyle;

  @override
  Widget build(BuildContext context) {
    return Container(
      margin: EdgeInsets.only(right: 10),
      child: Row(
        children: [
          Text(
            'View all',
            style: mystyle,
          ),
          Icon(
            Icons.chevron_right,
            color: Colors.white,
          )
        ],
      ),
    );
  }
}
