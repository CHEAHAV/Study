import 'package:flutter/material.dart';

class AppbarcartCompanents extends StatelessWidget {
  const AppbarcartCompanents({super.key});

  @override
  Widget build(BuildContext context) {
    return Padding(
      padding: const EdgeInsets.only(top: 50),
      child: Row(
        mainAxisAlignment: MainAxisAlignment.spaceBetween,
        children: [
          Container(
            decoration: BoxDecoration(boxShadow: const [
              BoxShadow(
                  color: Color.fromARGB(255, 206, 206, 206),
                  blurRadius: 26,
                  offset: Offset(4.0, 4.0))
            ], borderRadius: BorderRadius.circular(50), color: Colors.white),
            child: IconButton(
                onPressed: () {}, icon: const Icon(Icons.arrow_back_ios_new)),
          ),
          const Text(
            'My Cart',
            style: TextStyle(
                color: Colors.black, fontWeight: FontWeight.w400, fontSize: 18),
          ),
          Container(
            decoration: BoxDecoration(boxShadow: const [
              BoxShadow(
                  color: Color.fromARGB(255, 206, 206, 206),
                  blurRadius: 26,
                  offset: Offset(4.0, 4.0))
            ], borderRadius: BorderRadius.circular(50), color: Colors.white),
            child: IconButton(
                onPressed: () {}, icon: const Icon(Icons.more_horiz)),
          )
        ],
      ),
    );
  }
}
