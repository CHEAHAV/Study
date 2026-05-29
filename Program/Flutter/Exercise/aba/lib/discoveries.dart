import 'package:flutter/material.dart';

class Discoveries extends StatelessWidget {
  Discoveries({super.key});
  final mystyle =
      TextStyle(fontSize: 16, fontWeight: FontWeight.bold, color: Colors.white);
  @override
  Widget build(BuildContext context) {
    return SizedBox(
      height: 160,
      child: ListView(
        scrollDirection: Axis.horizontal,
        children: [
          Container(
            margin: EdgeInsets.only(left: 2),
            decoration: BoxDecoration(
              border: Border.all(color: Colors.white, width: 3),
              borderRadius: BorderRadius.circular(25),
            ),
            child: Container(
              margin: EdgeInsets.all(5),
              width: 100,
              height: 150,
              decoration: BoxDecoration(
                image: DecorationImage(
                    image: AssetImage('assets/images/coin.jpg'),
                    fit: BoxFit.cover),
                borderRadius: BorderRadius.circular(15),
              ),
              child:
                  Column(mainAxisAlignment: MainAxisAlignment.end, children: [
                Container(
                  margin: EdgeInsets.all(5),
                  child: Text(
                    'One top to all your cashbacks',
                    style: mystyle,
                  ),
                )
              ]),
            ),
          ),
          SizedBox(width: 5),
          Container(
            decoration: BoxDecoration(
              border: Border.all(color: Colors.white, width: 3),
              borderRadius: BorderRadius.circular(25),
            ),
            child: Container(
              margin: EdgeInsets.all(5),
              width: 100,
              height: 150,
              decoration: BoxDecoration(
                image: DecorationImage(
                    image: AssetImage('assets/images/service.jpg'),
                    fit: BoxFit.cover),
                borderRadius: BorderRadius.circular(15),
              ),
              child:
                  Column(mainAxisAlignment: MainAxisAlignment.end, children: [
                Container(
                  margin: EdgeInsets.all(5),
                  child: Text(
                    'Explore Services',
                    style: mystyle,
                  ),
                )
              ]),
            ),
          ),
          SizedBox(width: 5),
          Container(
            decoration: BoxDecoration(
              border: Border.all(color: Colors.white, width: 3),
              borderRadius: BorderRadius.circular(25),
            ),
            child: Container(
              margin: EdgeInsets.all(5),
              width: 100,
              height: 150,
              decoration: BoxDecoration(
                image: DecorationImage(
                    image: AssetImage('assets/images/settings.jpg'),
                    fit: BoxFit.cover),
                borderRadius: BorderRadius.circular(15),
              ),
              child:
                  Column(mainAxisAlignment: MainAxisAlignment.end, children: [
                Container(
                  margin: EdgeInsets.all(5),
                  child: Text(
                    'Settings Made Easy',
                    style: mystyle,
                  ),
                )
              ]),
            ),
          ),
          SizedBox(width: 5),
          Container(
            decoration: BoxDecoration(
              border: Border.all(color: Colors.white, width: 3),
              borderRadius: BorderRadius.circular(25),
            ),
            child: Container(
              margin: EdgeInsets.all(5),
              width: 100,
              height: 150,
              decoration: BoxDecoration(
                image: DecorationImage(
                    image: AssetImage('assets/images/a.jpg'),
                    fit: BoxFit.cover),
                borderRadius: BorderRadius.circular(15),
              ),
              child:
                  Column(mainAxisAlignment: MainAxisAlignment.end, children: [
                Container(
                  margin: EdgeInsets.all(5),
                  child: Text(
                    'Adjustment font size',
                    style: mystyle,
                  ),
                )
              ]),
            ),
          ),
          SizedBox(width: 5),
          Container(
            decoration: BoxDecoration(
              border: Border.all(color: Colors.white, width: 3),
              borderRadius: BorderRadius.circular(25),
            ),
            child: Container(
              margin: EdgeInsets.all(5),
              width: 100,
              height: 150,
              decoration: BoxDecoration(
                image: DecorationImage(
                    image: AssetImage('assets/images/icons.jpg'),
                    fit: BoxFit.cover),
                borderRadius: BorderRadius.circular(15),
              ),
              child:
                  Column(mainAxisAlignment: MainAxisAlignment.end, children: [
                Container(
                  margin: EdgeInsets.all(5),
                  child: Text(
                    'Customize your app icons',
                    style: mystyle,
                  ),
                )
              ]),
            ),
          ),
          SizedBox(width: 5),
          Container(
            decoration: BoxDecoration(
              border: Border.all(color: Colors.white, width: 3),
              borderRadius: BorderRadius.circular(25),
            ),
            child: Container(
              margin: EdgeInsets.all(5),
              width: 100,
              height: 150,
              decoration: BoxDecoration(
                image: DecorationImage(
                    image: AssetImage('assets/images/background.jpg'),
                    fit: BoxFit.cover),
                borderRadius: BorderRadius.circular(15),
              ),
              child:
                  Column(mainAxisAlignment: MainAxisAlignment.end, children: [
                Container(
                  margin: EdgeInsets.all(5),
                  child: Text(
                    'Background options',
                    style: mystyle,
                  ),
                )
              ]),
            ),
          ),
          SizedBox(width: 5),
          Container(
            decoration: BoxDecoration(
              border: Border.all(color: Colors.white, width: 3),
              borderRadius: BorderRadius.circular(25),
            ),
            child: Container(
              margin: EdgeInsets.all(5),
              width: 100,
              height: 150,
              decoration: BoxDecoration(
                image: DecorationImage(
                    image: AssetImage('assets/images/mode.jpg'),
                    fit: BoxFit.cover),
                borderRadius: BorderRadius.circular(15),
              ),
              child:
                  Column(mainAxisAlignment: MainAxisAlignment.end, children: [
                Container(
                  margin: EdgeInsets.all(5),
                  child: Text(
                    'Light/Dark mode',
                    style: mystyle,
                  ),
                )
              ]),
            ),
          ),
          SizedBox(width: 5),
          Container(
            decoration: BoxDecoration(
              border: Border.all(color: Colors.white, width: 3),
              borderRadius: BorderRadius.circular(25),
            ),
            child: Container(
              margin: EdgeInsets.all(5),
              width: 100,
              height: 150,
              decoration: BoxDecoration(
                image: DecorationImage(
                    image: AssetImage('assets/images/widgets.jpg'),
                    fit: BoxFit.cover),
                borderRadius: BorderRadius.circular(15),
              ),
              child:
                  Column(mainAxisAlignment: MainAxisAlignment.end, children: [
                Container(
                  margin: EdgeInsets.all(5),
                  child: Text(
                    'Move widgets as you like',
                    style: mystyle,
                  ),
                )
              ]),
            ),
          ),
          SizedBox(width: 5),
          Container(
            decoration: BoxDecoration(
              border: Border.all(color: Colors.white, width: 3),
              borderRadius: BorderRadius.circular(25),
            ),
            child: Container(
              margin: EdgeInsets.all(5),
              width: 100,
              height: 150,
              decoration: BoxDecoration(
                image: DecorationImage(
                    image: AssetImage('assets/images/recorder.jpg'),
                    fit: BoxFit.cover),
                borderRadius: BorderRadius.circular(15),
              ),
              child:
                  Column(mainAxisAlignment: MainAxisAlignment.end, children: [
                Container(
                  margin: EdgeInsets.all(5),
                  child: Text(
                    'Recorder you icons',
                    style: mystyle,
                  ),
                )
              ]),
            ),
          ),
          SizedBox(width: 5),
          Container(
            decoration: BoxDecoration(
              border: Border.all(color: Colors.white, width: 3),
              borderRadius: BorderRadius.circular(25),
            ),
            child: Container(
              margin: EdgeInsets.all(5),
              width: 100,
              height: 150,
              decoration: BoxDecoration(
                image: DecorationImage(
                    image: AssetImage('assets/images/eod.jpg'),
                    fit: BoxFit.cover),
                borderRadius: BorderRadius.circular(15),
              ),
              child:
                  Column(mainAxisAlignment: MainAxisAlignment.end, children: [
                Container(
                  margin: EdgeInsets.all(5),
                  child: Text(
                    'Enable or disable widgets',
                    style: mystyle,
                  ),
                )
              ]),
            ),
          ),
          SizedBox(width: 5),
          Container(
            decoration: BoxDecoration(
              border: Border.all(color: Colors.white, width: 3),
              borderRadius: BorderRadius.circular(25),
            ),
            child: Container(
              margin: EdgeInsets.all(5),
              width: 100,
              height: 150,
              decoration: BoxDecoration(
                image: DecorationImage(
                    image: AssetImage('assets/images/easy.jpg'),
                    fit: BoxFit.cover),
                borderRadius: BorderRadius.circular(15),
              ),
              child:
                  Column(mainAxisAlignment: MainAxisAlignment.end, children: [
                Container(
                  margin: EdgeInsets.all(5),
                  child: Text(
                    'Easy Topping Up Anytime!',
                    style: mystyle,
                  ),
                )
              ]),
            ),
          ),
          SizedBox(width: 5),
          Container(
            decoration: BoxDecoration(
              border: Border.all(color: Colors.white, width: 3),
              borderRadius: BorderRadius.circular(25),
            ),
            child: Container(
              margin: EdgeInsets.all(5),
              width: 100,
              height: 150,
              decoration: BoxDecoration(
                image: DecorationImage(
                    image: AssetImage('assets/images/easier.jpg'),
                    fit: BoxFit.cover),
                borderRadius: BorderRadius.circular(15),
              ),
              child:
                  Column(mainAxisAlignment: MainAxisAlignment.end, children: [
                Container(
                  margin: EdgeInsets.all(5),
                  child: Text(
                    'Quicker, Easier, and FREE!',
                    style: mystyle,
                  ),
                )
              ]),
            ),
          ),
        ],
      ),
    );
  }
}
