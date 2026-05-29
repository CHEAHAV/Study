import 'package:get/get.dart';
import 'package:light_mode/theme/theme.dart';

class ThemeController extends GetxController {
  RxBool isDark = false.obs;
  void switchTheme(bool value) async {
    isDark.value = value;
    Get.changeTheme(isDark.value ? AppTheme.dardMode: AppTheme.lightMode);
  }
}
