//import 'package:flutter/foundation.dart';
import 'package:flutter/material.dart';

void main() {
  runApp(const MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      home: HomeScreen(),
      debugShowCheckedModeBanner: false,
    );
  }
}

// ignore: must_be_immutable
class HomeScreen extends StatelessWidget {
  HomeScreen({super.key});

  final List<Category> categories = [
    Category(icon: Icons.monetization_on, title: "Wallet"),
    Category(icon: Icons.wallet_giftcard_rounded, title: "Delivery"),
    Category(icon: Icons.message_rounded, title: "Message"),
    Category(icon: Icons.currency_bitcoin, title: "Service"),
    Category(icon: Icons.phone, title: "Phone"),
    Category(icon: Icons.fmd_good_sharp, title: "Location"),
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        leading: const Icon(
          Icons.menu,
          size: 40,
          color: Colors.black,
        ),
        centerTitle: true,
        title: const Text(
          'User  setting',
          style: TextStyle(
            fontFamily: 'Young Heart',
            fontSize: 30,
          ),
        ),
        actions: const [
          Icon(Icons.home_outlined, size: 40, color: Colors.black),
          SizedBox(
            width: 20,
          ),
        ],
      ),
      body: Padding(
        padding:
            const EdgeInsets.only(left: 10, top: 25, right: 10, bottom: 10),
        child: ListView(
          children: [
            Container(
              //width: double.infinity,
              width: MediaQuery.of(context).size.width,
              height: 230,
              decoration: BoxDecoration(
                borderRadius: BorderRadius.circular(30),
                color: Colors.blue,
              ),
              child: Column(
                children: <Widget>[
                  const Padding(
                      padding: EdgeInsets.only(
                    top: 10,
                  )),
                  const ListTile(
                    leading: CircleAvatar(
                      radius: 30,
                      backgroundImage: NetworkImage(
                          'https://scontent.fpnh18-5.fna.fbcdn.net/v/t39.30808-1/352515171_112077815245997_144026195824188405_n.jpg?stp=dst-jpg_p200x200&_nc_cat=1&ccb=1-7&_nc_sid=5f2048&_nc_eui2=AeGW3vtVnMUnSDeJCucEwQM-5bwvq-HDsgvlvC-r4cOyC7Ne1jPASOk5k9Wainx4EU8Ss9uLBrIunh9bKIM182az&_nc_ohc=7IBOT2qYZL0Q7kNvgFoIXkI&_nc_pt=1&_nc_ht=scontent.fpnh18-5.fna&oh=00_AYB9NTrLVe2N6fVTMB_0M4Nc5PGnM12DtuS4FYDxM3K_7Q&oe=665532D5'),
                    ),
                    title: Padding(
                      padding: EdgeInsets.only(left: 17),
                      child: Text(
                        'KMENG TOCH',
                        style: TextStyle(
                            fontFamily: 'Wrong Delivery', fontSize: 30),
                      ),
                    ),
                    subtitle: Padding(
                      padding: EdgeInsets.only(left: 25),
                      child: Text(
                        'Flutter Developer',
                        style: TextStyle(
                          fontFamily: 'PTSerif-BoldItalic',
                          fontSize: 20,
                        ),
                      ),
                    ),
                  ),
                  Padding(
                    padding: const EdgeInsets.only(top: 50),
                    child: Row(
                      crossAxisAlignment: CrossAxisAlignment.center,
                      mainAxisAlignment: MainAxisAlignment.spaceAround,
                      children: [
                        categoryIncontainer(title: '267', subTitle: 'Track'),
                        categoryIncontainer(title: '39', subTitle: 'Coupons'),
                        categoryIncontainer(title: '846', subTitle: 'Collect'),
                        categoryIncontainer(title: '84', subTitle: 'Develop'),
                      ],
                    ),
                  ),
                ],
              ),
            ),
            Padding(
              padding: const EdgeInsets.only(top: 15),
              child: SizedBox(
                width: double.infinity,
                height: 120,
                child: ListView.builder(
                  itemCount: categories.length,
                  scrollDirection: Axis.horizontal,
                  itemBuilder: (context, index) => categoryInListView(
                      categories[index].icon, categories[index].title),
                ),
              ),
            ),
            const Column(
              children: <Widget>[
                Card(
                  child: ListTile(
                    leading: SizedBox(
                      height: 60,
                      width: 60,
                      child: CircleAvatar(
                        backgroundImage: NetworkImage(
                            'https://i.pinimg.com/474x/6c/c1/77/6cc17731628f43bec123add42f25c843.jpg'),
                      ),
                    ),
                    title: Text(
                      'Address',
                      style: TextStyle(
                          fontFamily: 'PTSerif-BoldItalic',
                          fontSize: 20,
                          fontWeight: FontWeight.bold),
                    ),
                    subtitle: Text(
                      'Ensure your harvesting address',
                      style: TextStyle(
                        fontFamily: 'PTSerif-BoldItalic',
                        fontSize: 15,
                      ),
                    ),
                  ),
                ),
                Card(
                  child: ListTile(
                    leading: SizedBox(
                      height: 60,
                      width: 60,
                      child: CircleAvatar(
                        backgroundImage: NetworkImage(
                            'https://i.pinimg.com/564x/bb/7c/ba/bb7cbac5c1ea05604803bc99002fc202.jpg'),
                      ),
                    ),
                    title: Text(
                      'Privacy',
                      style: TextStyle(
                          fontFamily: 'PTSerif-BoldItalic',
                          fontSize: 20,
                          fontWeight: FontWeight.bold),
                    ),
                    subtitle: Text(
                      'System permission change',
                      style: TextStyle(
                        fontFamily: 'PTSerif-BoldItalic',
                        fontSize: 15,
                      ),
                    ),
                  ),
                ),
                Card(
                  child: ListTile(
                    leading: SizedBox(
                      height: 60,
                      width: 60,
                      child: CircleAvatar(
                        backgroundImage: NetworkImage(
                            'https://i.pinimg.com/564x/2b/1b/41/2b1b418daad9f202f8b209f3bfbfd53e.jpg'),
                      ),
                    ),
                    title: Text(
                      'General',
                      style: TextStyle(
                          fontFamily: 'PTSerif-BoldItalic',
                          fontSize: 20,
                          fontWeight: FontWeight.bold),
                    ),
                    subtitle: Text(
                      'Basic function setting',
                      style: TextStyle(
                        fontFamily: 'PTSerif-BoldItalic',
                        fontSize: 15,
                      ),
                    ),
                  ),
                ),
                Card(
                  child: ListTile(
                    leading: SizedBox(
                      height: 60,
                      width: 60,
                      child: CircleAvatar(
                        backgroundImage: NetworkImage(
                            'https://i.pinimg.com/564x/14/49/38/144938ee98c6203f122fc8cb91992859.jpg'),
                      ),
                    ),
                    title: Text(
                      'Notifications',
                      style: TextStyle(
                          fontFamily: 'PTSerif-BoldItalic',
                          fontSize: 20,
                          fontWeight: FontWeight.bold),
                    ),
                    subtitle: Text(
                      'Tack over the news in time',
                      style: TextStyle(
                        fontFamily: 'PTSerif-BoldItalic',
                        fontSize: 15,
                      ),
                    ),
                  ),
                ),
                Card(
                  child: ListTile(
                    leading: SizedBox(
                      height: 60,
                      width: 60,
                      child: CircleAvatar(
                        backgroundImage: NetworkImage(
                            'https://i.pinimg.com/564x/0c/35/b5/0c35b5b882306ac9a1630e77d934e632.jpg'),
                      ),
                    ),
                    title: Text(
                      'Support',
                      style: TextStyle(
                          fontFamily: 'PTSerif-BoldItalic',
                          fontSize: 20,
                          fontWeight: FontWeight.bold),
                    ),
                    subtitle: Text(
                      'We are here to help',
                      style: TextStyle(
                        fontFamily: 'PTSerif-BoldItalic',
                        fontSize: 15,
                      ),
                    ),
                  ),
                ),
                Card(
                  child: ListTile(
                    leading: SizedBox(
                      height: 60,
                      width: 60,
                      child: CircleAvatar(
                        backgroundImage: NetworkImage(
                            'https://i.pinimg.com/564x/ab/5b/e1/ab5be12fc44b1e2969d2ba7774975ecd.jpg'),
                      ),
                    ),
                    title: Text(
                      'Shopping Cart',
                      style: TextStyle(
                          fontFamily: 'PTSerif-BoldItalic',
                          fontSize: 20,
                          fontWeight: FontWeight.bold),
                    ),
                    subtitle: Text(
                      'You can buy everything tht we have',
                      style: TextStyle(
                        fontFamily: 'PTSerif-BoldItalic',
                        fontSize: 15,
                      ),
                    ),
                  ),
                ),
                Card(
                  child: ListTile(
                    leading: SizedBox(
                      height: 60,
                      width: 60,
                      child: CircleAvatar(
                        backgroundImage: NetworkImage(
                            'https://i.pinimg.com/564x/2b/48/9d/2b489d57df7a42b17a7754094a16f2d7.jpg'),
                      ),
                    ),
                    title: Text(
                      'About',
                      style: TextStyle(
                          fontFamily: 'PTSerif-BoldItalic',
                          fontSize: 20,
                          fontWeight: FontWeight.bold),
                    ),
                    subtitle: Text(
                      'You know about us. I can show you',
                      style: TextStyle(
                        fontFamily: 'PTSerif-BoldItalic',
                        fontSize: 15,
                      ),
                    ),
                  ),
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }

  Column categoryIncontainer(
      {required String title, required String subTitle}) {
    return Column(
      children: [
        Text(
          title,
          style: const TextStyle(
            fontFamily: 'PTSerif-BoldItalic',
            fontSize: 18,
          ),
        ),
        Text(
          subTitle,
          style: const TextStyle(
            fontFamily: 'PTSerif-BoldItalic',
            fontSize: 18,
          ),
        )
      ],
    );
  }

  Widget categoryInListView(IconData icon, String title) {
    return Padding(
      padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 8),
      child: Column(
        children: [
          Container(
            width: 65,
            height: 65,
            decoration: BoxDecoration(
              color: Colors.grey[350],
              shape: BoxShape.circle,
            ),
            child: Icon(icon, size: 40),
          ),
          Text(
            title,
            style: const TextStyle(
              fontFamily: 'PTSerif-BoldItalic',
              fontSize: 15,
            ),
          )
        ],
      ),
    );
  }
}

class Category {
  final IconData icon;
  final String title;
  Category({required this.icon, required this.title});
}
