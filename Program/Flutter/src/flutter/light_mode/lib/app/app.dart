import 'package:flutter/cupertino.dart';
import 'package:flutter/material.dart';
import 'package:get/get.dart';
import 'package:light_mode/getx/theme_controller.dart';

class MyApp extends StatelessWidget {
  MyApp({super.key});
  final ThemeController controller = Get.put(ThemeController());
  final visible = true.obs;
  @override
  Widget build(BuildContext context) {
    return Obx(() => Scaffold(
          appBar: AppBar(
            centerTitle: true,
            title: const Text("Dark Mode and Light Mode"),
          ),
          body: Visibility(
              visible: visible.value,
              child: Center(
                child: CupertinoSwitch(
                    value: controller.isDark.value,
                    onChanged: (value) async {
                      controller.switchTheme(value);
                    }),
              )),
        ));
  }
}
