import 'package:firebase/feature/models/product_model.dart';
import 'package:flutter/cupertino.dart';
import 'package:flutter/material.dart';

class Shop extends StatelessWidget {
  Shop({super.key});
  final emailCtr = TextEditingController();
  final passCtr = TextEditingController();
  final product = [
    ProductModel(
        id: 1,
        title: "Lamborghini sport",
        detail: " A lot of product in this",
        price: 15.99,
        size: 15,
        colors: [
          "red",
          "blue",
          "black"
        ],
        images: [
          "https://i.pinimg.com/736x/9e/12/a3/9e12a3368e0d4bfadfd6321f1af87218.jpg"
        ])
  ];
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      drawer: const Drawer(),
      appBar: AppBar(
        automaticallyImplyLeading: false,
        centerTitle: true,
        title: const Text("Product",
            style: TextStyle(color: Colors.white, fontFamily: 'Cafe')),
        actions: [
          const SizedBox(
            width: 15,
          ),
          TextButton(
              onPressed: () =>
                  Navigator.pushNamed(context, '/signin').whenComplete(() {
                    passCtr.text = "";
                    emailCtr.text = "";
                  }),
              child: const Text(
                "Log out",
                style: TextStyle(
                    fontFamily: 'school',
                    color: Colors.white,
                    fontWeight: FontWeight.bold),
              ))
        ],
      ),
      body: GridView.builder(
          gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
              crossAxisCount: 2,
              mainAxisExtent: 200,
              crossAxisSpacing: 5,
              mainAxisSpacing: 5),
          itemCount: 10,
          itemBuilder: (_, index) => Container(
                padding: const EdgeInsets.all(16),
                child: Column(
                  mainAxisAlignment: MainAxisAlignment.start,
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    CupertinoTextSelectionToolbarButton(
                      onPressed: () => Navigator.pushNamed(context, '/detail'),
                      child: Image(
                        image: NetworkImage(product[0].images[0]),
                      ),
                    ),
                    Text(
                      product[0].title,
                      style: Theme.of(context).textTheme.bodyMedium!.apply(
                            color: Colors.grey[700],
                          ),
                    ),
                    Text(
                      '\$ ${product[0].price}',
                      style: Theme.of(context).textTheme.bodyMedium!.apply(
                            color: Colors.black,
                            fontWeightDelta: DateTime.july,
                          ),
                    ),
                  ],
                ),
              )),
    );
  }
}
