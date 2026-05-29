
import 'package:flutter/material.dart';
import 'package:get/get.dart';
import 'package:getx/getx/counter.dart';
import 'package:getx/home/second_screen.dart';

class FirstScreen extends StatelessWidget {
  FirstScreen({super.key});
  final counterX = Get.put(CounterX());

  @override
  Widget build(BuildContext context) {
    return GetBuilder<CounterX>(
        builder: (_) => Scaffold(
              appBar: AppBar(
                backgroundColor: Colors.blue,
                centerTitle: true,
                title: const Text("FirstScreen"),
                actions: [
                  IconButton(
                      onPressed: () => Navigator.push(
                          context,
                          MaterialPageRoute(
                            builder: (context) => SecondScreen(),
                          )),
                      icon: const Icon(Icons.forward))
                ],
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
                  FloatingActionButton(onPressed:() async => counterX.decremment(),
                  tooltip: "Decremment",
                  child: const Icon(Icons.remove),
                  ),
                  FloatingActionButton(onPressed: () async => counterX.incremment(),
                  tooltip: "Incremment",
                  child: const Icon(Icons.add)
                  )
                ],
              ),
            ));
  }
}
