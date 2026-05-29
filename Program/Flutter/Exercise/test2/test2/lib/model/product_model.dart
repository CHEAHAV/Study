class ProductModel {
  final int id;
  final String titel;
  final String image;
  final double price;
  final List<String> size;
  final String descreiption;
  late int counter;
  final List<String> morepreveriew;
  final bool favorites;
  final String relaseDate;
  final int categaryId;

  ProductModel({
    required this.id,
    required this.image,
    required this.titel,
    required this.price,
    required this.size,
    required this.descreiption,
    required this.morepreveriew,
    required this.favorites,
    required this.relaseDate,
    required this.categaryId,
  });
}

final List<ProductModel> Lstproduct = [
  ProductModel(
    id: 1,
    image: 'lib/asset/Lstprodut/black-removebg-preview.png',
    titel: 'AriPods Black',
    price: 132.00,
    size: ['45', '56'],
    descreiption:
        "The AirPods 3 borrow some of the Pros' key features — including their sleek looks and immersive Spatial Audio — but pack them into a simpler and more affordable design that",
    morepreveriew: [
      'lib/asset/Lstprodut/Aripods-removebg-preview.png',
      'lib/asset/Lstprodut/Aripods-removebg-preview.png',
    ],
    favorites: false,
    relaseDate: '2024-07-2',
    categaryId: 1,
  ),
  ProductModel(
    id: 2,
    image: 'lib/asset/Lstprodut/iphone-15-pro-gray-removebg-preview.png',
    titel: 'Iphone 15 Por Max',
    price: 1200.00,
    size: ['45', '56'],
    descreiption:
        "The AirPods 3 borrow some of the Pros' key features — including their sleek looks and immersive Spatial Audio — but pack them into a simpler and more affordable design that",
    morepreveriew: [
      'lib/asset/Lstprodut/Aripods-removebg-preview.png',
      'lib/asset/Lstprodut/Aripods-removebg-preview.png',
    ],
    favorites: false,
    relaseDate: '2024-07-2',
    categaryId: 1,
  ),
  ProductModel(
    id: 3,
    image: 'lib/asset/Lstprodut/11108371_ALT05-removebg-preview.png',
    titel: 'Iphone 15 Por Max',
    price: 1200.00,
    size: ['45', '56'],
    descreiption:
        "The AirPods 3 borrow some of the Pros' key features — including their sleek looks and immersive Spatial Audio — but pack them into a simpler and more affordable design that",
    morepreveriew: [
      'lib/asset/Lstprodut/Aripods-removebg-preview.png',
      'lib/asset/Lstprodut/Aripods-removebg-preview.png',
    ],
    favorites: false,
    relaseDate: '2024-07-2',
    categaryId: 1,
  ),
  ProductModel(
    id: 4,
    image: 'lib/asset/Lstprodut/xbox.png',
    titel: 'Xbox series X',
    price: 1200.00,
    size: ["1T", "825 GB", "512 GB"],
    descreiption:
        "The AirPods 3 borrow some of the Pros' key features including their sleek looks and immersive Spatial Audio but pack them into a simpler and more affordable design thatThe AirPods 3 borrow some of the Pros' key features including their sleek looks and immersive Spatial Audio but pack them into a simpler and more affordable design that",
    morepreveriew: [
      'lib/asset/Lstprodut/Aripods-removebg-preview.png',
      'lib/asset/Lstprodut/Aripods-removebg-preview.png',
    ],
    favorites: false,
    relaseDate: '2024-07-2',
    categaryId: 1,
  ),
];
