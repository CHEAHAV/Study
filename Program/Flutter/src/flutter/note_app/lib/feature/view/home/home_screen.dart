import 'package:flutter/material.dart';
import 'package:get/get.dart';
import 'package:note_app/common/component/card_view.dart';
import 'package:note_app/common/component/icon_button.dart';
import 'package:note_app/common/component/n_app_bar.dart';
import 'package:note_app/common/style/colors.dart';
import 'package:note_app/feature/controller/note_controller.dart';
import 'package:note_app/feature/model/note_medel.dart';
import 'package:note_app/feature/view/form/filter.dart';
import 'package:note_app/feature/view/form/form.dart';

class HomeScreen extends StatelessWidget {
  HomeScreen({super.key});

  final controller = Get.put(NoteController());

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: NAppBar(
        title: "Note App",
        actions: [
          NIcon(
            icon: "assets/icons/search.png",
            even: () => Get.to(() => FielterScreen()),
          ),
        ],
      ),
      body: Obx(
        () => ListView(
          children: List.generate(
            controller.notes.length,
            (index) => Padding(
              padding: const EdgeInsets.only(
                left: 8,
                right: 8,
                top: 8,
                bottom: 0,
              ),
              child: NCard(
                note: NoteModel(
                  id: controller.notes[index].id,
                  title: controller.notes[index].title,
                  note: controller.notes[index].note,
                  date: controller.notes[index].date,
                ),
              ),
            ),
          ),
        ),
      ),
      floatingActionButton: GestureDetector(
        onTap: () => Get.to(() => FormNote()),
        child: const CircleAvatar(
          backgroundColor: NColors.primary,
          radius: 30,
          child: NIcon(
            icon: 'assets/icons/add.png',
            w: 24,
            h: 24,
          ),
        ),
      ),
    );
  }
}