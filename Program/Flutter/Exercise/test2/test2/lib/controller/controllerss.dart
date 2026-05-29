import 'package:flutter/material.dart';

class CategoryProvider extends ChangeNotifier {
  int isSelected = 0;

  void selectCategory(int index) {
    isSelected = index;
    notifyListeners();
  }
}
