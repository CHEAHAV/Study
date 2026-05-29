import 'package:flutter/material.dart';
import 'package:test2/model/product_model.dart';
import 'package:test2/view/detitel_screen.dart';

class RecommentedCompanets extends StatelessWidget {
  const RecommentedCompanets({super.key});

  @override
  Widget build(BuildContext context) {
    return GridView.builder(
      itemCount: Lstproduct.length,
      physics: const NeverScrollableScrollPhysics(),
      gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
        mainAxisSpacing: 10,
        crossAxisSpacing: 10,
        childAspectRatio: 1 / 1.4,
        crossAxisCount: 2,
      ),
      itemBuilder: (context, index) {
        return recommentItem(context, Lstproduct[index]);
      },
    );
  }
}

Widget recommentItem(BuildContext context, ProductModel productModel) {
  return GestureDetector(
    onTap: () {
      Navigator.push(
        context,
        MaterialPageRoute(
          builder: (context) => DetitelScreen(productModel: productModel),
        ),
      );
    },
    child: Container(
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(16),
        color: Colors.grey[200],
      ),
      child: Column(
        children: [
          Container(
            height: 180,
            width: double.infinity,
            decoration: BoxDecoration(
              boxShadow: const [
                BoxShadow(
                  color: Colors.white,
                  blurRadius: 16,
                  spreadRadius: 2,
                  offset: Offset(4.0, 4.0),
                ),
              ],
              borderRadius: BorderRadius.circular(16),
              color: const Color.fromARGB(255, 220, 218, 218).withOpacity(0.7),
            ),
            child: Image.asset(
              productModel.image,
              height: 130,
              width: 130,
              fit: BoxFit.cover,
            ),
          ),
          Padding(
            padding: const EdgeInsets.symmetric(vertical: 8.0),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  productModel.titel,
                  style: const TextStyle(color: Colors.grey),
                ),
                const SizedBox(height: 4),
                const Row(
                  children: [
                     Icon(
                      Icons.star,
                      color: Colors.orange,
                    ),
                     SizedBox(width: 4),
                     Text('4.9'),
                     Spacer(),
                    Text(
                      "\$132.00",
                      style:  TextStyle(
                          fontWeight: FontWeight.bold, fontSize: 18),
                    ),
                  ],
                ),
              ],
            ),
          ),
        ],
      ),
    ),
  );
}
