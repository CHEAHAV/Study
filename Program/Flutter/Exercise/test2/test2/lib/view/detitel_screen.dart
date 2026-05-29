import 'package:flutter/material.dart';

import 'package:smooth_page_indicator/smooth_page_indicator.dart';
import 'package:test2/companents/Cart_companents.dart';
import 'package:test2/companents/detaile_companents.dart';
import 'package:test2/model/product_model.dart';

// ignore: must_be_immutable
class DetitelScreen extends StatelessWidget {
  final ProductModel productModel;

  DetitelScreen({Key? key, required this.productModel}) : super(key: key);
  int isSelected = 0;
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      resizeToAvoidBottomInset: false,
      backgroundColor: Colors.white,
      body: SingleChildScrollView(
        child: SizedBox(
          height: 800,
          child: Column(
            children: [
              Stack(
                children: [
                  Container(
                    height: 460,
                    decoration: BoxDecoration(
                      borderRadius: const BorderRadius.only(
                          topLeft: Radius.circular(12),
                          topRight: Radius.circular(12)),
                      color: Colors.grey[200],
                    ),
                  ),
                  Positioned(
                    top: 60,
                    child: SizedBox(
                      height: 400,
                      width: 400,
                      child: Image.asset(productModel.image),
                    ),
                  ),
                  Row(
                    children: [
                      Padding(
                        padding: const EdgeInsets.symmetric(
                            vertical: 50, horizontal: 20),
                        child: GestureDetector(
                          onTap: () {
                            Navigator.pop(context);
                          },
                          child: Container(
                            height: 45,
                            width: 45,
                            decoration: BoxDecoration(
                              boxShadow: const [
                                BoxShadow(
                                  color: Colors.white,
                                  blurRadius: 16,
                                  offset: Offset(0, 7),
                                )
                              ],
                              borderRadius: BorderRadius.circular(50),
                              color: Colors.white,
                            ),
                            child: const Icon(Icons.arrow_back_ios_new),
                          ),
                        ),
                      ),
                      const Spacer(),
                      Container(
                        height: 45,
                        width: 45,
                        decoration: BoxDecoration(
                            borderRadius: BorderRadius.circular(50),
                            color: Colors.white),
                        child: Center(
                            child: IconButton(
                          onPressed: () {},
                          icon: const Icon(
                            Icons.favorite,
                            color: Colors.red,
                          ),
                        )),
                      ),
                      const SizedBox(
                        width: 10,
                      ),
                      Container(
                        height: 45,
                        width: 45,
                        decoration: BoxDecoration(
                            borderRadius: BorderRadius.circular(50),
                            color: Colors.white),
                        child: Center(
                          child: IconButton(
                              onPressed: () {},
                              icon: Image.asset('lib/asset/icon/upload.png')),
                        ),
                      ),
                      const SizedBox(
                        width: 20,
                      )
                    ],
                  ),
                  const Positioned(
                    bottom: 40,
                    left: 140,
                    child: AnimatedSmoothIndicator(
                      activeIndex: 1,
                      count: 6,
                      effect: WormEffect(),
                    ),
                  )
                ],
              ),
              DetaileCompanents(productModel: productModel),
            ],
          ),
        ),
      ),
      bottomNavigationBar: CartCompanents(productModel: productModel),
    );
  }
}
