// ignore: file_names
import 'package:flutter/material.dart';

import 'package:test2/companents/Textfield_com.dart'; // Assuming this is your custom text field component
import 'package:test2/companents/bottomnavigator.dart';
import 'package:test2/companents/Categary_widget.dart';
import 'package:test2/companents/caselside_companents.dart';
import 'package:test2/companents/heander_companets.dart';
import 'package:test2/companents/recommented_companets.dart'; // Assuming this is your custom bottom navigator component

class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.grey[200],
      body: SafeArea(
        child: RefreshIndicator(
          onRefresh: () async {
            await Future.delayed(const Duration(seconds: 2));
          },
          child: const SingleChildScrollView(
            child: Padding(
              padding: EdgeInsets.symmetric(horizontal: 12),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  HeanderCompanets(),
                  SizedBox(height: 10),
                  // Search product
                  Textfieldcompanents(
                    hittext: 'Search',
                    icon: Icon(Icons.search),
                  ),
                  SizedBox(height: 10),
                  CaselsideCompanents(),
                  Row(
                    children: [
                      Text(
                        'Categories',
                        style: TextStyle(
                          color: Colors.black,
                          fontWeight: FontWeight.w600,
                          fontSize: 18,
                        ),
                      ),
                      Spacer(),
                      Text(
                        'See All',
                        style: TextStyle(
                          color: Colors.green,
                          fontWeight: FontWeight.w600,
                          fontSize: 14,
                        ),
                      ),
                    ],
                  ),
                  SizedBox(height: 60, child: CategaryWidget()),
                  SizedBox(
                    width: double.infinity,
                    height: 800,
                    child: RecommentedCompanets(),
                  ),
                ],
              ),
            ),
          ),
        ),
      ),
      bottomNavigationBar:
          const Bottomnavigatorcompanets(), // Replace with your custom bottom navigation component
    );
  }
}
