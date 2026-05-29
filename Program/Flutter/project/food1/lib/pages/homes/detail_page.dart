import 'package:flutter/material.dart';
import 'package:food1/styles/app_styles.dart';

class DetailPage extends StatefulWidget {
  const DetailPage({super.key});

  @override
  State<DetailPage> createState() => _DetailPageState();
}

class _DetailPageState extends State<DetailPage> {
  int qty = 1;
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: Container(
        margin: EdgeInsets.only(top: 50, left: 20, right: 20),
        decoration: BoxDecoration(),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            GestureDetector(
              onTap: () {
                Navigator.pop(context);
              },
              child: Icon(
                Icons.arrow_back_ios_new_outlined,
                color: Colors.black,
              ),
            ),
            Container(
              decoration: BoxDecoration(),
              child: ClipOval(
                child: Image.asset(
                  "assets/images/burger/burger1.jpg",
                  width: MediaQuery.of(context).size.width,
                  height: MediaQuery.of(context).size.height / 2.5,
                  fit: BoxFit.fill,
                ),
              ),
            ),
            SizedBox(height: 20),
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    Text(
                      "Delicious Burger",
                      style: AppStyles.simpleboolTextStyle(),
                    ),
                    SizedBox(height: 5),
                    Text("Burger King", style: AppStyles.boolTextStyle()),
                  ],
                ),
                GestureDetector(
                  onTap: () {
                    if (qty > 1) {
                      setState(() {
                        qty--;
                      });
                    }
                  },
                  child: Container(
                    padding: EdgeInsets.all(8),
                    decoration: BoxDecoration(
                      borderRadius: BorderRadius.circular(12),
                      color: Colors.black,
                    ),
                    child: Icon(Icons.remove, color: Colors.white),
                  ),
                ),
                Container(
                  width: 50,
                  padding: EdgeInsets.all(8),
                  decoration: BoxDecoration(
                    borderRadius: BorderRadius.circular(12),
                    color: Colors.grey[200],
                  ),
                  child: Center(
                    child: Text(
                      qty.toString(),
                      style: AppStyles.boolTextStyle(),
                    ),
                  ),
                ),
                GestureDetector(
                  onTap: () {
                    setState(() {
                      qty++;
                    });
                  },
                  child: Container(
                    padding: EdgeInsets.all(8),
                    decoration: BoxDecoration(
                      borderRadius: BorderRadius.circular(12),
                      color: Colors.black,
                    ),
                    child: Icon(Icons.add, color: Colors.white),
                  ),
                ),
              ],
            ),
            SizedBox(height: 20),
            Text(
              "Food is far more than just biological fuel; it is a universal language that weaves together culture, history, and personal identity. Every dish tells a story, from the complex spices of a family heirloom recipe to the simple comfort of a crusty loaf of bread. The act of sharing a meal acts as a social glue, bridging gaps between people and creating a space for conversation and connection.",
              style: AppStyles.simpleTextStyle(),
              maxLines: 5,
              overflow: TextOverflow.ellipsis,
            ),
            SizedBox(height: 20),
            Row(
              children: [
                Text(
                  "Delevery Time : ",
                  style: AppStyles.simpleboolTextStyle(),
                ),
                SizedBox(width: 10),
                Icon(Icons.timer, color: Colors.grey),
                SizedBox(width: 5),
                Text("25 min", style: AppStyles.simpleboolTextStyle()),
              ],
            ),
            Spacer(),
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                Column(
                  children: [
                    Text("Total Price", style: AppStyles.boolTextStyle()),
                    Text(
                      " \$${(qty * 5).toString()}",
                      style: AppStyles.boolTextStyle(),
                    ),
                  ],
                ),
                GestureDetector(
                  onTap: () {},
                  child: Container(
                    decoration: BoxDecoration(
                      color: Colors.black,
                      borderRadius: BorderRadius.circular(12),
                    ),
                    child: Padding(
                      padding: const EdgeInsets.all(12.0),
                      child: Row(
                        children: [
                          Text(
                            "Add to card",
                            style: AppStyles.simpleboolTextStyle().copyWith(
                              color: Colors.white,
                            ),
                          ),
                          SizedBox(width: 10),
                          Icon(
                            Icons.shopping_cart_outlined,
                            color: Colors.white,
                          ),
                        ],
                      ),
                    ),
                  ),
                ),
              ],
            ),
            SizedBox(height: 50),
          ],
        ),
      ),
    );
  }
}
