import 'package:flutter/material.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      home: const HomePage(),
    );
  }
}

class HomePage extends StatefulWidget {
  const HomePage({super.key});

  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  final TextEditingController numberController = TextEditingController();
  final TextEditingController resultController = TextEditingController();

  void calculateSum() {
    int n = int.tryParse(numberController.text) ?? 0;

    int sum = 0;
    String expression = "";

    for (int i = 1; i <= n; i++) {
      sum += i;
      expression += i.toString();
      if (i < n) {
        expression += "+";
      }
    }

    setState(() {
      resultController.text = "$expression = $sum";
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(centerTitle: true),
      body: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          children: [
            const Text(
              "Find Sum of Number",
              style: TextStyle(fontSize: 22, fontWeight: FontWeight.bold),
            ),
            const SizedBox(height: 20),

            /// Input
            TextField(
              controller: numberController,
              decoration: const InputDecoration(
                border: OutlineInputBorder(),
                labelText: "Enter Number",
              ),
              keyboardType: TextInputType.number,
            ),

            const SizedBox(height: 20),

            /// Button
            SizedBox(
              width: double.infinity,
              child: ElevatedButton(
                onPressed: calculateSum,
                child: const Text("Submit"),
              ),
            ),

            const SizedBox(height: 20),

            /// Result
            TextField(
              controller: resultController,
              readOnly: true,
              decoration: const InputDecoration(
                border: OutlineInputBorder(),
                labelText: "Result of Sum",
              ),
            ),
          ],
        ),
      ),
    );
  }
}
