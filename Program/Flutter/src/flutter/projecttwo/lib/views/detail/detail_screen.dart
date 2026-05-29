import 'package:flutter/material.dart';
import 'package:projecttwo/controller/product_controller.dart';
import 'package:projecttwo/model/product_model.dart';

class DetailProduct extends StatefulWidget {
  const DetailProduct({super.key, required this.index, required this.product});
  final int index;
  final ProductModel product;

  @override
  State<DetailProduct> createState() => _DetailProductState();
}

class _DetailProductState extends State<DetailProduct> {
  final controller = ProductController();
  String? selectedSize;
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      drawer: const Drawer(),
      appBar: AppBar(
        backgroundColor: Theme.of(context).colorScheme.primary,
        leading: const Icon(
          Icons.menu,
          color: Colors.white,
        ),
        title: const Text(
          'Ten II',
          style: TextStyle(
            fontFamily: 'PTSerif-BoldItalic',
            fontSize: 20,
            fontWeight: FontWeight.bold,
            color: Colors.white,
          ),
        ),
        actions: const [
          Icon(
            Icons.search,
            color: Colors.white,
          ),
          SizedBox(
            width: 20,
          ),
          Icon(
            Icons.notifications,
            color: Colors.white,
          ),
          SizedBox(
            width: 20,
          ),
          Icon(
            Icons.settings,
            color: Colors.white,
          ),
          SizedBox(
            width: 20,
          ),
          Text(
            'Login',
            style: TextStyle(
              fontFamily: 'PTSerif-BoldItalic',
              fontSize: 20,
              fontWeight: FontWeight.bold,
              color: Colors.white,
            ),
          ),
          SizedBox(
            width: 20,
          )
        ],
      ),
      body: SingleChildScrollView(
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            // Image
            Hero(
              tag: widget.product.id,
              child: Container(
                padding: const EdgeInsets.symmetric(horizontal: 15),
                width: double.infinity,
                height: 700,
                child: Image.asset(
                  widget.product.images,
                  fit: BoxFit.cover,
                ),
              ),
            ),
            const SizedBox(
              height: 15,
            ),
            // Category
            Padding(
              padding: const EdgeInsets.symmetric(horizontal: 15),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Row(
                    mainAxisAlignment: MainAxisAlignment.spaceBetween,
                    children: [
                      Text(
                        widget.product.category,
                        style: TextStyle(
                          fontFamily: 'PTSerif-BoldItalic',
                          fontSize: 20,
                          color: Colors.grey[800],
                          fontWeight: FontWeight.bold,
                        ),
                      ),
                      // Icons
                      IconButton(
                        onPressed: () => setState(() {
                          controller.toogle(widget.index);
                        }),
                        icon: Icon(
                          !widget.product.save
                              ? Icons.bookmark_border
                              : Icons.bookmark,
                          color: widget.product.save ? Colors.amber : null,
                          size: 28,
                        ),
                      ),
                    ],
                  ),
                ],
              ),
            ),
            // Price
            Padding(
              padding: const EdgeInsets.symmetric(horizontal: 23),
              child: Text(
                '\$ ${widget.product.price}',
                style: TextStyle(
                    fontFamily: '',
                    fontSize: 20,
                    color: Colors.grey[800],
                    fontWeight: FontWeight.bold),
              ),
            ),
            const SizedBox(
              height: 18,
            ),
            // Size
            Padding(
              padding: const EdgeInsets.symmetric(horizontal: 15),
              child: Container(
                height: 60,
                width: double.infinity,
                decoration: BoxDecoration(
                  border: Border.all(color: Colors.grey),
                  borderRadius: BorderRadius.circular(8),
                ),
                child: DropdownButton(
                  value: selectedSize,
                  isExpanded: true,
                  padding: const EdgeInsets.all(8),
                  style: TextStyle(
                    fontFamily: 'PTSerif-BoldItalic',
                    fontSize: 18,
                    color: Colors.grey[800],
                  ),
                  items: widget.product.size
                      .map<DropdownMenuItem<String>>(
                        (value) => DropdownMenuItem(
                          value: value,
                          child: Text(value),
                        ),
                      )
                      .toList(),
                  onChanged: (value) {
                    setState(() {
                      selectedSize = value;
                    });
                  },
                ),
              ),
            ),
            const SizedBox(
              height: 20,
            ),
            // QTY
             Padding(
              padding:  const EdgeInsets.symmetric(horizontal: 20),
              child: Row(
                children: [
                  GestureDetector(
                    onTap: () {
                      setState(() {
                        controller.list[widget.index].qty > 0
                            ? controller.list[widget.index].qty--
                            : null;
                      });
                    },
                    child: Container(
                      width: 80,
                      height: 40,
                      color: Colors.grey[200],
                      child: const Icon(Icons.remove),
                    ),
                  ),
                  const SizedBox(
                    width: 10,
                  ),
                  Container(
                    width: 80,
                    height: 40,
                    color: Colors.grey[200],
                    alignment: Alignment.center,
                    child: Text(
                      '${controller.list[widget.index].qty}',
                      style: TextStyle(
                        fontFamily: 'PTSerif-BoldItalic',
                        fontSize: 24,
                        color: Colors.grey[800],
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                  ),
                  const SizedBox(
                    width: 10,
                  ),
                  GestureDetector(
                    onTap: () {
                      setState(() {
                        controller.list[widget.index].qty++;
                      });
                    },
                    child: Container(
                      width: 80,
                      height: 40,
                      color: Colors.grey[200],
                      child: const Icon(Icons.add),
                    ),
                  ),
                ],
              ),
            ),
            const SizedBox(
              height: 20,
            ),
            // Descriptions
            Padding(
              padding: const EdgeInsets.symmetric(horizontal: 20),
              child: Text(
                widget.product.decription,
                textAlign: TextAlign.center,
                softWrap: true,
                style: const TextStyle(
                  fontFamily: 'PTSerif-BoldItalic',
                  fontSize: 18,
                  color: Color.fromARGB(255, 59, 58, 58),
                ),
              ),
            ),
          ],
        ),
      ),
    );
  }
}
