import 'package:flutter/material.dart';
import 'package:test2/model/product_model.dart';
import 'package:test2/view/Cart_screen.dart';

class CartCompanents extends StatelessWidget {
  final ProductModel productModel;
  const CartCompanents({super.key, required this.productModel});

  @override
  Widget build(BuildContext context) {
    return SizedBox(
      height: 110,
      child: Stack(
        children: [
          Container(
            width: double.infinity,
            height: 110,
            decoration: BoxDecoration(
              boxShadow: [
                BoxShadow(
                  color: Colors.grey.withOpacity(0.5),
                  blurRadius: 19,
                  spreadRadius: 2,
                  offset: const Offset(4.0, 4.0),
                ),
              ],
              borderRadius: BorderRadius.circular(16),
              color: Colors.white,
            ),
          ),
          Positioned(
            right: 20,
            bottom: 40,
            child: Row(
              children: [
                Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const Text(
                      '\$650.00',
                      style: TextStyle(
                        color: Colors.grey,
                        fontSize: 18,
                        decoration: TextDecoration.lineThrough,
                      ),
                    ),
                    Text(
                      '\$${productModel.price.toString()}',
                      style: const TextStyle(
                        fontWeight: FontWeight.bold,
                        fontSize: 25,
                      ),
                    ),
                  ],
                ),
                const SizedBox(width: 10),
                GestureDetector(
                  onTap: () {
                    Navigator.push(
                      context,
                      MaterialPageRoute(
                          builder: (context) => const CartScreen()),
                    );
                  },
                  child: Container(
                    height: 60,
                    width: 240,
                    decoration: BoxDecoration(
                      boxShadow: [
                        BoxShadow(
                          color: Colors.grey.withOpacity(0.5),
                          blurRadius: 19,
                          spreadRadius: 2,
                          offset: const Offset(4.0, 4.0),
                        ),
                      ],
                      borderRadius: BorderRadius.circular(16),
                      color: Colors.green,
                    ),
                    child: const Center(
                      child: Text(
                        'Add to Cart',
                        style: TextStyle(
                          color: Colors.white,
                          fontWeight: FontWeight.w500,
                          fontSize: 18,
                        ),
                      ),
                    ),
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
