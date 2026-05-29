class Book {
  final int id;
  final String title;
  final String author;
  final String filePath;

  Book({required this.id, required this.title, required this.author, required this.filePath});

  factory Book.fromJson(Map<String, dynamic> json) {
    return Book(
      id: json['id'],
      title: json['title'],
      author: json['author'],
      filePath: json['file_path'],
    );
  }
}