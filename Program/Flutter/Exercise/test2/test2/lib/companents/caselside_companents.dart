import 'package:flutter/material.dart';

class CaselsideCompanents extends StatelessWidget {
  const CaselsideCompanents({super.key});

  @override
  Widget build(BuildContext context) {
    return Stack(children: [
      SizedBox(
        width: 400,
        height: 160,
        child: ClipRRect(
          borderRadius: BorderRadius.circular(12),
          child: Image.asset(
            'lib/asset/icon/poster.jpg',
            height: 200,
            fit: BoxFit
                .cover, // Added fit property to fit the image within bounds
          ),
        ),
      ),
      Padding(
        padding: EdgeInsets.all(8.0),
        child: Column(
          mainAxisAlignment: MainAxisAlignment.start,
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Text(
              'Clearance',
              style: TextStyle(
                  color: Colors.white,
                  fontWeight: FontWeight.bold,
                  fontSize: 28),
            ),
            const Text(
              'Sale',
              style: TextStyle(
                  color: Colors.white,
                  fontWeight: FontWeight.bold,
                  fontSize: 28),
            ),
            Padding(
              padding: const EdgeInsets.symmetric(horizontal: 40),
              child: Row(
                children: [
                  Container(
                    height: 35,
                    width: 120,
                    decoration: BoxDecoration(
                        borderRadius: BorderRadius.circular(16),
                        color: Colors.white),
                    child: const Center(
                        child: Text(
                      '%   Up to 50%',
                      style:
                          TextStyle(color: Color.fromARGB(255, 131, 112, 200)),
                    )),
                  ),
                ],
              ),
            )
          ],
        ),
      )
    ]);
  }
}
