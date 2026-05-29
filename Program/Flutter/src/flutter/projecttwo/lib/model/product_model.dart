class ProductModel {
  int id;
  String category;
  double price;
  bool save;
  String images;
  int qty;
  List<String> size;
  String decription;

  ProductModel({
    required this.id,
    required this.category,
    required this.price,
    required this.save,
    required this.images,
    required this.qty,
    required this.size,
    required this.decription,
  });
}
