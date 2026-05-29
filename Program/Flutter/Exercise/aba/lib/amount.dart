import 'package:flutter/material.dart';

class Amount extends StatelessWidget {
  const Amount({
    super.key,
  });

  @override
  Widget build(BuildContext context) {
    return Stack(
      children: [
        Opacity(
          opacity: 0.9,
          child: Center(
            child: Container(
              width: 350,
              height: 200,
              decoration: BoxDecoration(
                color: const Color.fromARGB(255, 129, 131, 133),
                borderRadius: BorderRadius.circular(30),
              ),
            ),
          ),
        ),
        Center(
          child: Container(
            margin: EdgeInsets.only(top: 10),
            width: 330,
            height: 180,
            decoration: BoxDecoration(
              image: DecorationImage(
                  image: AssetImage('assets/images/account.jpg'),
                  fit: BoxFit.cover),
              borderRadius: BorderRadius.circular(25),
            ),
          ),
        ),
      ],
    );
  }
}
