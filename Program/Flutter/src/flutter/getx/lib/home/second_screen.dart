import 'package:flutter/material.dart';
import 'package:get/get.dart';
import 'package:getx/getx/counter.dart';

class SecondScreen extends StatelessWidget {
  SecondScreen({super.key});
  final counterX = Get.put(CounterX());

  @override
  Widget build(BuildContext context) {
    return GetBuilder<CounterX>(builder: (context) {
      return Scaffold(
        appBar: AppBar(
          backgroundColor: Colors.blue,
          centerTitle: true,
          title: const Text("SecondScreen"),
        ),
        body: Center(
          child: Text(
            counterX.counter.value.toString(),
            style: const TextStyle(fontSize: 40),
          ),
        ),
        floatingActionButton: Row(
          mainAxisAlignment: MainAxisAlignment.spaceEvenly,
          children: [
            FloatingActionButton(
              onPressed: () async => counterX.decremment(),
              tooltip: 'Decremment',
              child: const Icon(Icons.remove),
            ),
            FloatingActionButton(
              onPressed: () async => counterX.incremment(),
              tooltip: 'Incremment',
              child: const Icon(Icons.add),
            )
          ],
        ),
      );
    });
  }
}
