import 'package:flutter/material.dart';
import 'package:food1/components/show_item.dart';
import 'package:food1/pages/homes/detail_page.dart';
import 'package:food1/styles/app_styles.dart';

class Homepage extends StatefulWidget {
  const Homepage({super.key});

  @override
  State<Homepage> createState() => _HomepageState();
}

class _HomepageState extends State<Homepage> {
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Container(
        margin: EdgeInsets.only(top: 50, left: 20, right: 20),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Text("Monkey.D_Snoopy", style: AppStyles.boolTextStyle()),
                Container(
                  padding: EdgeInsets.all(3),
                  decoration: BoxDecoration(
                    color: Colors.black,
                    borderRadius: BorderRadius.circular(16),
                  ),
                  child: IconButton(
                    onPressed: () {},
                    icon: Icon(
                      Icons.shopping_cart_outlined,
                      color: Colors.white,
                    ),
                  ),
                ),
              ],
            ),
            SizedBox(height: 20),
            Text("Delicious Food", style: AppStyles.headLineTextStyle()),
            Text(
              "Discover and Get Greet Food",
              style: AppStyles.lightTextStyle(),
            ),
            SizedBox(height: 20),
            // main item show
            ShowItem(),
            SizedBox(height: 20),
            SingleChildScrollView(
              scrollDirection: Axis.horizontal,
              child: GestureDetector(
                onTap: () {
                  Navigator.push(
                    context,
                    MaterialPageRoute(builder: (context) => DetailPage()),
                  );
                },
                child: Row(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Container(
                      margin: EdgeInsets.all(4),
                      child: Material(
                        elevation: 5,
                        borderRadius: BorderRadius.circular(16),
                        child: Container(
                          padding: EdgeInsets.all(10),
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Container(
                                decoration: BoxDecoration(),
                                child: ClipOval(
                                  child: Image.asset(
                                    "assets/images/burger/burger1.jpg",
                                    width: 150,
                                    height: 150,
                                  ),
                                ),
                              ),
                              Text(
                                "Bugger",
                                style: AppStyles.simpleboolTextStyle(),
                              ),
                              SizedBox(height: 5),
                              Text(
                                "Delicious Bugger",
                                style: AppStyles.simpleTextStyle(),
                              ),
                              SizedBox(height: 5),
                              Text("\$15", style: AppStyles.boolTextStyle()),
                            ],
                          ),
                        ),
                      ),
                    ),
                    SizedBox(width: 15),
                    Container(
                      margin: EdgeInsets.all(4),
                      child: Material(
                        elevation: 5,
                        borderRadius: BorderRadius.circular(16),
                        child: Container(
                          padding: EdgeInsets.all(10),
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Container(
                                decoration: BoxDecoration(),
                                child: ClipOval(
                                  child: Image.asset(
                                    "assets/images/burger/burger2.jpg",
                                    width: 150,
                                    height: 150,
                                  ),
                                ),
                              ),
                              Text(
                                "Bugger",
                                style: AppStyles.simpleboolTextStyle(),
                              ),
                              SizedBox(height: 5),
                              Text(
                                "Delicious Bugger",
                                style: AppStyles.simpleTextStyle(),
                              ),
                              SizedBox(height: 5),
                              Text("\$15", style: AppStyles.boolTextStyle()),
                            ],
                          ),
                        ),
                      ),
                    ),
                    SizedBox(width: 15),
                    Container(
                      margin: EdgeInsets.all(4),
                      child: Material(
                        elevation: 5,
                        borderRadius: BorderRadius.circular(16),
                        child: Container(
                          padding: EdgeInsets.all(10),
                          child: Column(
                            crossAxisAlignment: CrossAxisAlignment.start,
                            children: [
                              Container(
                                decoration: BoxDecoration(),
                                child: ClipOval(
                                  child: Image.asset(
                                    "assets/images/burger/burger3.jpg",
                                    width: 150,
                                    height: 150,
                                  ),
                                ),
                              ),
                              Text(
                                "Bugger",
                                style: AppStyles.simpleboolTextStyle(),
                              ),
                              SizedBox(height: 5),
                              Text(
                                "Delicious Bugger",
                                style: AppStyles.simpleTextStyle(),
                              ),
                              SizedBox(height: 5),
                              Text("\$15", style: AppStyles.boolTextStyle()),
                            ],
                          ),
                        ),
                      ),
                    ),
                  ],
                ),
              ),
            ),
            SizedBox(height: 20),
            Material(
              elevation: 5,
              borderRadius: BorderRadius.circular(16),
              child: Container(
                padding: EdgeInsets.all(10),
                child: Row(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Container(
                      decoration: BoxDecoration(),
                      child: ClipOval(
                        child: Image.asset(
                          "assets/images/burger/burger1.jpg",
                          width: 120,
                          height: 120,
                        ),
                      ),
                    ),
                    SizedBox(width: 15),
                    Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text("Burger", style: AppStyles.boolTextStyle()),
                        SizedBox(height: 5),
                        Text(
                          "Delicious Burger",
                          style: AppStyles.simpleTextStyle(),
                        ),
                        SizedBox(height: 5),
                        Text("\$15", style: AppStyles.boolTextStyle()),
                      ],
                    ),
                  ],
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}
