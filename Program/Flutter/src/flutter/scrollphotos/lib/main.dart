// ignore_for_file: must_be_immutable

import 'package:carousel_slider/carousel_slider.dart';
import 'package:flutter/material.dart';


void main() {
  runApp(const MyApp());
}

class MyApp extends StatefulWidget {
  const MyApp({super.key});

  @override
  State<MyApp> createState() => _MyAppState();
}

class _MyAppState extends State<MyApp> {
  @override
  Widget build(BuildContext context) {
    return const MaterialApp(
      home: HomeScreen(),
      debugShowCheckedModeBanner: false,
    );
  }
}

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  int page = 0;

  final items = [
    "https://scontent.fpnh18-1.fna.fbcdn.net/v/t39.30808-6/444964928_954833596644927_2405713093645394757_n.jpg?_nc_cat=110&ccb=1-7&_nc_sid=5f2048&_nc_eui2=AeEp6YEaBc9E6-hKotGITWa7vikGqa36Zgy-KQaprfpmDH1GupCTmeW-D60nU-dLULSq1KsKXWTBtIpexE3xNEvb&_nc_ohc=6bI8eP2LcwIQ7kNvgEflvGD&_nc_pt=1&_nc_zt=23&_nc_ht=scontent.fpnh18-1.fna&oh=00_AYD43y7KK2dRmCHRcoalvOKZgVnq4m5Iomu3UAebeRoSng&oe=6653E4E8",
    "https://scontent.fpnh18-1.fna.fbcdn.net/v/t39.30808-6/441498498_954833616644925_5604625243035086130_n.jpg?_nc_cat=108&ccb=1-7&_nc_sid=5f2048&_nc_eui2=AeGUO94fNiaUKoNRmX-YCeh2Q2Wh_oaSPTpDZaH-hpI9Oiv72tV6ixR_BNqr1bOEtejOIy0MD2yazCS1c7CnUz_D&_nc_ohc=S-7IGc1sc08Q7kNvgHxp1qP&_nc_pt=1&_nc_zt=23&_nc_ht=scontent.fpnh18-1.fna&oh=00_AYDUjCZ4Nt-Wy4IV8sg1vOJOjh9NDxP6PHmy13Oz2PmU-w&oe=6654133A",
    "https://scontent.fpnh18-1.fna.fbcdn.net/v/t39.30808-6/441585167_951685290293091_5404309723368695019_n.jpg?_nc_cat=100&ccb=1-7&_nc_sid=5f2048&_nc_eui2=AeFvHYGqZyi-rMgoZfeqp7qPdQWGpWqXZbR1BYalapdltKM-2H71kn2-N9D_WKNCG4z6_smj6R-o5guXZLHahvVT&_nc_ohc=XmAw0asb6PEQ7kNvgHQyK7_&_nc_pt=1&_nc_zt=23&_nc_ht=scontent.fpnh18-1.fna&oh=00_AYAR7Cytm_ZaewF7YkSa4hgnO_pVYPJQAtiBMAE5r2SzjQ&oe=6653EAFA",
    "https://scontent.fpnh18-1.fna.fbcdn.net/v/t39.30808-6/439788302_122141970608148114_464374022004304723_n.jpg?_nc_cat=100&ccb=1-7&_nc_sid=5f2048&_nc_eui2=AeFCFi1rjuGfoqlC9a3EYAOKWpKngqQ2oxZakqeCpDajFj8K6CXOxS7YUn53rfjgtoA6bXvOGJFQdhq7dXvpoM_U&_nc_ohc=EkRi10S1q3oQ7kNvgH1tE3y&_nc_pt=1&_nc_zt=23&_nc_ht=scontent.fpnh18-1.fna&oh=00_AYC6zsmGeJNbkwgN4C8G7fU2V0ubKhnKIaQjUh3MbdJF5w&oe=665468CF",
    "https://scontent.fpnh18-4.fna.fbcdn.net/v/t39.30808-6/439756524_122141970434148114_6439105360605821508_n.jpg?_nc_cat=104&ccb=1-7&_nc_sid=5f2048&_nc_eui2=AeHJbjYSQ8WjPTWc8idc6368m8gYH95lKL2byBgf3mUove9irpqFNbpdSmYjSI8PrKTAl_rZ3U1cTiodHB3XUUb8&_nc_ohc=KCCFaTXqeboQ7kNvgGXYqvB&_nc_pt=1&_nc_zt=23&_nc_ht=scontent.fpnh18-4.fna&oh=00_AYCtz8UAJz_7TRu90W65Nn3xSt_OtFXnNzjuCa900ETDFg&oe=66548C0D",
    "https://scontent.fpnh18-5.fna.fbcdn.net/v/t39.30808-6/435070419_925082499620037_485202263246507165_n.jpg?_nc_cat=111&ccb=1-7&_nc_sid=5f2048&_nc_eui2=AeGNnKE43pPVEZx_lPRRTvAuuNbFoerTQWO41sWh6tNBY1J1AFvQC3mRqL4pv8mYREQdwb_JtEG-zDNrlGmPyvgf&_nc_ohc=0gGfmQ-qltMQ7kNvgF6yZD9&_nc_pt=1&_nc_zt=23&_nc_ht=scontent.fpnh18-5.fna&oh=00_AYBkPWbhdQMop4QzxXqa6mEpc7thyQGZ1yq1U1ob-60XTQ&oe=6653FE54",
    "https://scontent.fpnh18-1.fna.fbcdn.net/v/t39.30808-6/435005029_925082619620025_687003095272596377_n.jpg?_nc_cat=108&ccb=1-7&_nc_sid=5f2048&_nc_eui2=AeEVbpsnZFcFGtFUDftsTaVXPWJpC7eAfbc9YmkLt4B9t7q7OM4Hj8HtWhOXj7tJgQVgxlBFwIKDl-zWVWjo79MV&_nc_ohc=zxylbRaiw_MQ7kNvgH8zAaI&_nc_pt=1&_nc_zt=23&_nc_ht=scontent.fpnh18-1.fna&oh=00_AYBxFtkx4_V8ckUUTrMmVYffdRbUtEaRtbVbGPwQbrBrqA&oe=6653EC96",
    "https://scontent.fpnh18-5.fna.fbcdn.net/v/t39.30808-6/434998705_925082506286703_7204845138278268927_n.jpg?_nc_cat=107&ccb=1-7&_nc_sid=5f2048&_nc_eui2=AeGime-8JTUCpRhm3rf7E27CAaj_8LqO-0IBqP_wuo77QjtTC2oBy_-P1DxQiLYMDhrLJ7iiLNw-Vg6PrcJgZGo_&_nc_ohc=hazllGQXA50Q7kNvgETnVxt&_nc_pt=1&_nc_zt=23&_nc_ht=scontent.fpnh18-5.fna&oh=00_AYCdEpkmXoGZMNPmnCcG353rbeNcSNqcYaFUtysp88OjAg&oe=66540C50",
  ];

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      drawer: const Drawer(),
      appBar: AppBar(
        backgroundColor: Colors.blue,
      ),
      body: Center(
        child: Column(
          children: [
            CarouselSlider(
                items: List.generate(
                    items.length, (index) => Image.network(items[index])),
                options: CarouselOptions(
                  height: 400,
                  aspectRatio: 16 / 9,
                  viewportFraction: 0.8,
                  initialPage: 0,
                  enableInfiniteScroll: true,
                  reverse: false,
                  autoPlay: true,
                  autoPlayInterval: const Duration(seconds: 3),
                  autoPlayAnimationDuration: const Duration(milliseconds: 800),
                  autoPlayCurve: Curves.fastOutSlowIn,
                  enlargeCenterPage: true,
                  enlargeFactor: 0.3,
                  onPageChanged: (index, reason) {
                    setState(() {
                      page = index;
                    });
                  },
                  scrollDirection: Axis.horizontal,
                )),
                 SizedBox(
                  width: double.infinity,
                  height: 10,
                  child: Row(
                    crossAxisAlignment: CrossAxisAlignment.center,
                    mainAxisAlignment: MainAxisAlignment.center,
                    children: List.generate(
                      items.length,
                       (index) =>  Padding(padding: const EdgeInsets.symmetric(horizontal: 4.0),
                       child: GestureDetector(
                        onTap: () {
                          
                        },
                        child: AnimatedContainer(duration: const Duration(milliseconds: 800),
                        width: index == page ? 30 : 18,
                        height: 8,
                        decoration: BoxDecoration(
                          color: index == page ? Colors.blue : Colors.grey[400],
                          borderRadius: BorderRadius.circular(8)
                        ),
                        ),
                       ),
                       ))
                  ),
                ),
          ],
        ),
      ),
    );
  }
}
