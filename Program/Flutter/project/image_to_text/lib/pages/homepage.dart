import 'dart:io';
import 'package:flutter/material.dart';
import 'package:flutter_gemini/flutter_gemini.dart';
import 'package:image_picker/image_picker.dart';

class HomePage extends StatefulWidget {
  const HomePage({super.key});

  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  // Variables
  File? _image;
  String? _description;
  bool _isLoading = false;
  final _picker = ImagePicker();
  final _textController = TextEditingController(); // Add this line
  List<Content> _chatHistory =
      []; // Add this line to store conversation history

  // Method to show a simple dialog for errors or information
  void _showErrorDialog(String message) {
    showDialog(
      context: context,
      builder: (ctx) => AlertDialog(
        title: Text('An Error Occurred!'),
        content: Text(message),
        actions: <Widget>[
          TextButton(
            child: Text('Okay'),
            onPressed: () {
              Navigator.of(ctx).pop();
            },
          ),
        ],
      ),
    );
  }

  // Pick image method
  Future<void> _pickImage(ImageSource source) async {
    try {
      setState(() {
        _image = null; // Clear previous image
        _description = null; // Clear previous description
        _chatHistory.clear(); // Clear chat history for a new image
      });

      final pickedFile = await _picker.pickImage(
        source: source,
        maxHeight: 1080,
        maxWidth: 1920,
        imageQuality: 85,
      );

      if (pickedFile != null) {
        setState(() {
          _image = File(pickedFile.path);
        });
        await _analyzeImage();
      }
    } catch (e) {
      _showErrorDialog('Error picking image: $e');
    }
  }

  // Analyze image method using the updated Gemini API
  Future<void> _analyzeImage() async {
    if (_image == null) return;

    setState(() {
      _isLoading = true;
    });

    try {
      String prompt =
          "Describe this image in detail with beginner words and long phrase.";
      final imageBytes = await _image!.readAsBytes();

      // Add the initial image and prompt to the chat history as the user's first turn
      _chatHistory.add(
        Content(parts: [Part.text(prompt), Part.bytes(imageBytes)]),
      );

      final gemini = Gemini.instance;
      // Send the entire chat history for a multi-turn conversation
      final response = await gemini.prompt(
        parts: _chatHistory
            .expand((content) => content.parts ?? [])
            .toList()
            .cast<Part>(),
      );

      final description =
          response?.content?.parts
              ?.whereType<TextPart>()
              .map((part) => part.text)
              .join('') ??
          'No description found.';

      // Add the AI's response to the chat history
      _chatHistory.add(Content(parts: [Part.text(description)]));

      setState(() {
        _description = description;
      });
    } on Exception catch (e) {
      _showErrorDialog('API Error: ${e.toString()}');
      setState(() {
        _description = 'Analysis failed due to API error. Please try again.';
      });
    } finally {
      setState(() {
        _isLoading = false;
      });
    }
  }

  // New method to send text prompts and continue the conversation
  Future<void> _sendTextPrompt() async {
    final text = _textController.text.trim();
    if (text.isEmpty || _isLoading) return;

    setState(() {
      _isLoading = true;
      _textController.clear();
    });

    try {
      // Add the new user prompt to the chat history
      _chatHistory.add(Content(parts: [Part.text(text)]));

      final gemini = Gemini.instance;
      // Send the updated chat history to the API
      final response = await gemini.prompt(
        parts: _chatHistory
            .expand((content) => content.parts ?? [])
            .toList()
            .cast<Part>(),
      );

      final newResponse =
          response?.content?.parts
              ?.whereType<TextPart>()
              .map((part) => part.text)
              .join('') ??
          'No description found.';

      // Add the new AI response to the chat history
      _chatHistory.add(Content(parts: [Part.text(newResponse)]));

      setState(() {
        _description =
            (_description ?? '') + '\n\n**You:** $text\n\n**AI:** $newResponse';
      });
    } on Exception catch (e) {
      _showErrorDialog('API Error: ${e.toString()}');
    } finally {
      setState(() {
        _isLoading = false;
      });
    }
  }

  @override
  void dispose() {
    _textController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text(
          'AI VISION APP',
          style: TextStyle(fontWeight: FontWeight.bold, color: Colors.grey),
        ),
        centerTitle: true,
      ),
      body: SafeArea(
        child: SingleChildScrollView(
          child: Padding(
            padding: EdgeInsets.all(16.0),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                // Display image
                Container(
                  height: 500,
                  decoration: BoxDecoration(
                    color: Colors.grey.shade300,
                    borderRadius: BorderRadius.circular(10),
                    border: Border.all(color: Colors.grey.shade400),
                  ),
                  child: ClipRRect(
                    borderRadius: BorderRadius.circular(10),
                    child: _image != null
                        ? Image.file(_image!, fit: BoxFit.cover)
                        : Center(
                            child: Text(
                              "Choose an image to analyze...",
                              style: TextStyle(
                                color: Colors.grey,
                                fontSize: 16,
                              ),
                            ),
                          ),
                  ),
                ),
                SizedBox(height: 20),
                // Buttons to pick image
                Row(
                  mainAxisAlignment: MainAxisAlignment.spaceEvenly,
                  children: [
                    Expanded(
                      child: ElevatedButton.icon(
                        onPressed: _isLoading
                            ? null
                            : () => _pickImage(ImageSource.camera),
                        icon: Icon(Icons.camera_alt),
                        label: Text("Take Photo"),
                      ),
                    ),
                    SizedBox(width: 10),
                    Expanded(
                      child: ElevatedButton.icon(
                        onPressed: _isLoading
                            ? null
                            : () => _pickImage(ImageSource.gallery),
                        icon: Icon(Icons.photo_library),
                        label: Text("Pick from Gallery"),
                      ),
                    ),
                  ],
                ),
                SizedBox(height: 20),
                // Description section
                Text(
                  'AI Description:',
                  style: TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
                ),
                SizedBox(height: 10),
                // Description content
                Container(
                  padding: EdgeInsets.all(12),
                  decoration: BoxDecoration(
                    color: Colors.grey.shade100,
                    borderRadius: BorderRadius.circular(10),
                    border: Border.all(color: Colors.grey.shade300),
                  ),
                  child: _isLoading && _description == null
                      ? Center(child: CircularProgressIndicator())
                      : Text(
                          _description ??
                              'The description will appear here after analysis.',
                          style: TextStyle(
                            fontSize: 16,
                            color: _description != null
                                ? Colors.black
                                : Colors.grey,
                            fontStyle: _description != null
                                ? FontStyle.normal
                                : FontStyle.italic,
                          ),
                        ),
                ),
                SizedBox(height: 10),
                // Text field and send button for continuous chat
                Row(
                  children: [
                    Expanded(
                      child: TextField(
                        controller: _textController,
                        decoration: InputDecoration(
                          hintText: 'Ask about the image...',
                          border: OutlineInputBorder(
                            borderRadius: BorderRadius.circular(6),
                          ),
                          contentPadding: EdgeInsets.symmetric(horizontal: 12),
                        ),
                      ),
                    ),
                    IconButton(
                      onPressed: _isLoading
                          ? null
                          : _sendTextPrompt, // Call the new method
                      icon: Icon(Icons.send),
                    ),
                  ],
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
