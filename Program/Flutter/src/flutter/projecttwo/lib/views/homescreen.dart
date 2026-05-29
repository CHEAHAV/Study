import 'package:flutter/material.dart';
import 'package:projecttwo/controller/product_controller.dart';
import 'package:projecttwo/model/product_model.dart';
import 'package:projecttwo/views/detail/detail_screen.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  final ProductController controller = ProductController();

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
            // Banner
            Container(
              width: double.infinity,
              color: Colors.yellow.shade300,
              child: Padding(
                padding:
                    const EdgeInsets.symmetric(horizontal: 30, vertical: 20),
                child: Text(
                  'Enjoy with 25% Off 🛒 on your 1st order only in TEN11 Mobile App and Website. Valid from today onward.',
                  textAlign: TextAlign.center,
                  softWrap: true,
                  style: TextStyle(
                    fontFamily: 'PTSerif-BoldItalic',
                    fontSize: 20,
                    fontWeight: FontWeight.bold,
                    color: Colors.indigo[900],
                  ),
                ),
              ),
            ),
            // title
            const Padding(
              padding: EdgeInsets.all(16),
              child: Text(
                'Spacail clothing New In (30 Items)',
                textAlign: TextAlign.center,
                softWrap: true,
                style: TextStyle(
                  fontFamily: 'PTSerif-BoldItalic',
                  fontSize: 20,
                  fontWeight: FontWeight.bold,
                ),
              ),
            ),
            // product
            Padding(
              padding: const EdgeInsets.symmetric(horizontal: 8),
              child: GridView.builder(
                  shrinkWrap: true,
                  padding: EdgeInsets.zero,
                  physics: const NeverScrollableScrollPhysics(),
                  gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
                    crossAxisCount: 2,
                    mainAxisExtent: 400,
                    crossAxisSpacing: 16,
                    mainAxisSpacing: 16,
                  ),
                  itemCount: controller.list.length,
                  itemBuilder: (_, index) =>
                      cardproduct(index, controller.list[index])),
            )
          ],
        ),
      ),
    );
  }

  Widget cardproduct(int index, ProductModel product) {
    return SizedBox(
      width: double.infinity,
      child: Column(
        children: [
          Flexible(
            flex: 4,
            child: GestureDetector(
              onTap: () => Navigator.push(
                context,
                MaterialPageRoute(
                  builder: (context) => DetailProduct(
                    index: index,
                    product: product,
                  ),
                ),
              ),
              child: Hero(
                tag: product.id,
                child: Image.asset(
                  product.images,
                  fit: BoxFit.cover,
                ),
              ),
            ),
          ),
          Flexible(
              flex: 1,
              child: Padding(
                padding: const EdgeInsets.symmetric(horizontal: 8),
                child: Column(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  mainAxisAlignment: MainAxisAlignment.center,
                  children: [
                    Row(
                      mainAxisAlignment: MainAxisAlignment.spaceBetween,
                      children: [
                        // Price
                        Text(
                          '\$ ${product.price}',
                          style: const TextStyle(
                              fontFamily: 'PTSerif-BoldItalic',
                              fontSize: 18,
                              fontWeight: FontWeight.w900),
                        ),
                        // Icons
                        IconButton(
                            onPressed: () {
                              setState(() {
                                controller.toogle(index);
                              });
                            },
                            icon: Icon(
                              !product.save
                                  ? Icons.bookmark_border
                                  : Icons.bookmark,
                              color: product.save ? Colors.amber : null,
                              size: 28,
                            ))
                      ],
                    ),
                    // Category
                    Text(
                      product.category,
                      overflow: TextOverflow.ellipsis,
                      style: const TextStyle(
                        fontFamily: 'PTSerif-BoldItalic',
                        fontSize: 16,
                      ),
                    ),
                  ],
                ),
              ))
        ],
      ),
    );
  }
}
