// ignore: file_names
class Book {
  final int id;
  final String name;
  final String author;

  Book({required this.id, required this.name, required this.author});

  // Convert Book into a map. The keys must correspond to the column names in the database.
  Map<String, dynamic> toMap() {
    return {'id': id, 'name': name, 'author': author};  
  }

  // Convert map into a Book
  static Book fromMap(Map<String, dynamic> map) {
    return Book(
      id: map['id'],
      name: map['name'],
      author: map['author'],
    );
  }
}
