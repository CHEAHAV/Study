
import 'package:flutter/widgets.dart';
import 'package:get/get.dart';
import 'package:light_mode/app/app.dart';
import 'package:light_mode/getx/theme_controller.dart';
import 'package:light_mode/theme/theme.dart';

class HomeScreen extends StatelessWidget {
  HomeScreen({super.key});
  final ThemeController controller = Get.put(ThemeController());

  @override
  Widget build(BuildContext context) {
    return Obx(() => GetMaterialApp(
          debugShowCheckedModeBanner: false,
          theme:
              controller.isDark.value ? AppTheme.dardMode : AppTheme.lightMode,
          home: MyApp(),
        ));
  }
}
