// ignore: file_names
import 'package:flutter/material.dart';
import 'package:provider/provider.dart';
// Check correct path and spelling
import 'package:test2/controller/controllerss.dart';
import 'package:test2/model/Categary_model.dart';
// Check correct path and spelling

class CategaryWidget extends StatelessWidget {
  const CategaryWidget({super.key});

  @override
  Widget build(BuildContext context) {
    return Consumer<CategoryProvider>(
      builder: (context, categoryProvider, _) => ListView.builder(
        scrollDirection: Axis.horizontal,
        itemCount: lstcategary.length,
        itemBuilder: (context, index) {
          final isSelected = categoryProvider.isSelected == index;
          return GestureDetector(
            onTap: () {
              categoryProvider.selectCategory(index);
            },
            child: Padding(
              padding: const EdgeInsets.only(top: 8, bottom: 8, left: 10),
              child: Container(
                decoration: BoxDecoration(
                  boxShadow: isSelected
                      ? [
                          const BoxShadow(
                            color: Colors.white,
                            blurRadius: 19,
                            spreadRadius: 2,
                            offset: Offset(4.0, 4.0),
                          ),
                        ]
                      : null,
                  color: isSelected ? Colors.green : Colors.grey[200],
                  borderRadius: BorderRadius.circular(12),
                  border: Border.all(
                    color: isSelected ? Colors.transparent : Colors.black,
                    width: 2,
                  ),
                ),
                child: Center(
                  child: Padding(
                    padding: const EdgeInsets.symmetric(horizontal: 15),
                    child: Text(
                      lstcategary[index].titel,
                      style: TextStyle(
                        color: isSelected ? Colors.white : Colors.black,
                        fontWeight: FontWeight.w600,
                        fontSize: 16,
                      ),
                    ),
                  ),
                ),
              ),
            ),
          );
        },
      ),
    );
  }
}
