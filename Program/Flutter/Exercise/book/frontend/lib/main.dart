import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;
import 'dart:convert';
import 'dart:io' show Platform;
import 'package:syncfusion_flutter_pdfviewer/pdfviewer.dart';

void main() => runApp(const MaterialApp(home: LibraryHomeScreen()));

class LibraryHomeScreen extends StatefulWidget {
  const LibraryHomeScreen({super.key});

  @override
  State<LibraryHomeScreen> createState() => _LibraryHomeScreenState();
}

class _LibraryHomeScreenState extends State<LibraryHomeScreen> {
  bool isRegistered = false;
  List books = [];
  bool isLoading = false;

String get baseUrl {
  if (kIsWeb) return "http://localhost:8000";
  if (Platform.isAndroid) return "http://10.0.2.2:8000"; // Important for Emulator
  return "http://127.0.0.1:8000";
}

  Future<void> fetchCatalog() async {
    setState(() => isLoading = true);
    try {
      final response = await http
          .get(Uri.parse('$baseUrl/books?registered=$isRegistered'))
          .timeout(const Duration(seconds: 5));

      if (response.statusCode == 200) {
        setState(() => books = jsonDecode(response.body));
      } else {
        setState(() => books = []);
        _showError("Access Denied: ${response.statusCode}");
      }
    } catch (e) {
      _showError("Connection failed: Check if server is running at $baseUrl");
    } finally {
      setState(() => isLoading = false);
    }
  }

  void _showError(String msg) {
    if (!mounted) return;
    ScaffoldMessenger.of(context).showSnackBar(SnackBar(content: Text(msg)));
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: const Text("Digital Library")),
      body: Column(
        children: [
          SwitchListTile(
            title: const Text("User Registration Status"),
            value: isRegistered,
            onChanged: (val) {
              setState(() => isRegistered = val);
              fetchCatalog();
            },
          ),
          if (isLoading) const LinearProgressIndicator(),
          Expanded(
            child: books.isEmpty
                ? const Center(
                    child: Text("Refresh to see books (Must be registered)"),
                  )
                : ListView.builder(
                    itemCount: books.length,
                    itemBuilder: (context, index) {
                      final book = books[index];
                      return ListTile(
                        leading: const Icon(Icons.book),
                        title: Text(book['title']),
                        onTap: () => Navigator.push(
                          context,
                          MaterialPageRoute(
                            builder: (context) => ReaderPage(
                              url: "$baseUrl/download-book",
                              title: book['title'],
                            ),
                          ),
                        ),
                      );
                    },
                  ),
          ),
        ],
      ),
    );
  }
}

class ReaderPage extends StatelessWidget {
  final String url;
  final String title;
  const ReaderPage({super.key, required this.url, required this.title});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(title: Text(title)),
      body: SfPdfViewer.network(
        url,
        // Add this to help the server/client negotiation
        headers: {
          "Accept": "application/pdf",
        },
        onDocumentLoadFailed: (details) {
          print("PDF Error: ${details.description}"); // Check your console for details
          ScaffoldMessenger.of(context).showSnackBar(
            SnackBar(content: Text("Error: ${details.description}"))
          );
        },
      ),
    );
  }
}
