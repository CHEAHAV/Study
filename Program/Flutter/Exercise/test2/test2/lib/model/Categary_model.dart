class CategaryModel {
  final int id;
  final String titel;
  final String description; // Assuming this is meant to be 'description'

  CategaryModel({
    required this.id,
    required this.titel,
    required this.description,
  });
}

List<CategaryModel> lstcategary = [
  CategaryModel(id: 1, titel: 'All', description: 'Very good'),
  CategaryModel(id: 2, titel: 'Handphone', description: 'Very good'),
  CategaryModel(id: 3, titel: 'Laptop', description: 'Very good'),
  CategaryModel(id: 4, titel: 'Computer', description: 'Very good'),
  CategaryModel(id: 5, titel: 'Sort', description: 'Very good'),
];
