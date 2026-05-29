import 'package:flutter/material.dart';
import 'package:test2/companents/appbarCart_companents.dart';
import 'package:test2/companents/listCart_companets.dart';

class CartScreen extends StatelessWidget {
  const CartScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.white,
      body: Padding(
        padding: const EdgeInsets.symmetric(horizontal: 12),
        child: Column(
          children: [
            const AppbarcartCompanents(),
            const SizedBox(height: 10),
            Expanded(
              child: SingleChildScrollView(
                scrollDirection: Axis.vertical,
                child: Container(
                  color: Colors.white.withOpacity(0.7),
                  child: const Column(
                    children: [
                      ListcartCompanets(),
                      ListcartCompanets(),
                      ListcartCompanets(),
                      ListcartCompanets(),
                    ],
                  ),
                ),
              ),
            ),
            SizedBox(
              height: 300,
              child: Column(
                children: [
                  const SizedBox(
                    height: 20,
                  ),
                  Container(
                    decoration: BoxDecoration(
                        borderRadius: BorderRadius.circular(16),
                        border: Border.all(
                            color: Colors.grey.withOpacity(0.7), width: 2)),
                    child: const Padding(
                      padding: EdgeInsets.all(14),
                      child: Row(
                        mainAxisAlignment: MainAxisAlignment.spaceBetween,
                        children: [
                          Text(
                            'ADK3AK',
                            style: TextStyle(
                              fontWeight: FontWeight.bold,
                            ),
                          ),
                          Spacer(),
                          Text(
                            'Promocode appiled',
                            style: TextStyle(
                                fontWeight: FontWeight.bold,
                                color: Colors.green),
                          ),
                          Icon(
                            Icons.check_circle,
                            color: Colors.green,
                          )
                        ],
                      ),
                    ),
                  ),
                  const ListTile(
                    title: Column(
                      children: [
                        SizedBox(
                          height: 10,
                        ),
                        Row(
                          mainAxisAlignment: MainAxisAlignment.spaceBetween,
                          children: [
                            Text('Subtotal'),
                            Text(
                              '\$800.00',
                              style: TextStyle(fontWeight: FontWeight.bold),
                            ),
                          ],
                        ),
                        SizedBox(
                          height: 5,
                        ),
                        Row(
                          mainAxisAlignment: MainAxisAlignment.spaceBetween,
                          children: [
                            Text('Delivery Fee:'),
                            Text(
                              '\$5',
                              style: TextStyle(fontWeight: FontWeight.bold),
                            ),
                          ],
                        ),
                        SizedBox(
                          height: 5,
                        ),
                        Row(
                          mainAxisAlignment: MainAxisAlignment.spaceBetween,
                          children: [
                            Text('Discount'),
                            Text(
                              '40%',
                              style: TextStyle(fontWeight: FontWeight.bold),
                            ),
                          ],
                        )
                      ],
                    ),
                  ),
                  const Divider(color: Colors.grey),
                  const Spacer(
                    flex: 1,
                  ),
                  Padding(
                    padding: const EdgeInsets.symmetric(horizontal: 15),
                    child: Container(
                      height: 60,
                      width: double.infinity,
                      decoration: BoxDecoration(
                          boxShadow: [
                            BoxShadow(
                              color: const Color.fromARGB(255, 218, 216, 216)
                                  .withOpacity(
                                      0.5), // Adjusted color and opacity
                              spreadRadius:
                                  0, // Adjust the spread radius as needed
                              blurRadius: 6,
                              offset: const Offset(4, 4.0), // Corrected offset
                            )
                          ],
                          borderRadius: BorderRadius.circular(16),
                          color: Colors.green),
                      child: const Center(
                          child: Text(
                        'Checkout for\$480',
                        style: TextStyle(
                            color: Colors.white,
                            fontWeight: FontWeight.w600,
                            fontSize: 19),
                      )),
                    ),
                  ),
                  const Spacer(
                    flex: 5,
                  ),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}
