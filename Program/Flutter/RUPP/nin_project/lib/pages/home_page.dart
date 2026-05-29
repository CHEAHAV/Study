import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';

class Homepage extends StatefulWidget {
  const Homepage({super.key});

  @override
  State<Homepage> createState() => _HomepageState();
}

class _HomepageState extends State<Homepage> {
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      drawer: Drawer(
        child: Center(
          child: Column(
            children: [
              SizedBox(height: 50),
              Container(
                width: 100,
                height: 100,
                decoration: BoxDecoration(
                  color: Colors.grey,
                  shape: BoxShape.circle,
                ),
                child: ClipOval(
                  child: Image.asset(
                    "assets/images/nin1.png",
                    fit: BoxFit.cover,
                  ),
                ),
              ),
              Divider(),
              SizedBox(height: 10),
              ListTile(
                leading: Icon(Icons.person),
                title: Text("Profile"),
                trailing: Text("1", style: TextStyle(color: Colors.red)),
              ),
              SizedBox(height: 10),
              ListTile(
                leading: Icon(Icons.card_giftcard_sharp),
                title: Text("Order"),
                trailing: Text("1", style: TextStyle(color: Colors.red)),
              ),
              SizedBox(height: 10),
              ListTile(
                leading: Icon(Icons.payment),
                title: Text("Payment"),
                trailing: Text("1", style: TextStyle(color: Colors.red)),
              ),
            ],
          ),
        ),
      ),
      appBar: AppBar(
        title: const Text(
          'My Project',
          style: TextStyle(fontWeight: FontWeight.bold, fontFamily: 'HARNGTON'),
        ),
        centerTitle: true,
        actions: [
          IconButton(onPressed: () {}, icon: Icon(Icons.search)),
          IconButton(onPressed: () {}, icon: Icon(Icons.shopping_cart)),
        ],
        backgroundColor: Colors.grey[300],
      ),
      body: SingleChildScrollView(
        child: Center(
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.center,
            children: [
              Text(
                "សាលារៀន",
                style: TextStyle(
                  fontFamily: 'AKBALTHOM KBACH REGULAR',
                  fontSize: 24,
                ),
              ),
              SizedBox(height: 10),
              Text(
                "សាកលវិទ្យាល័យភូមិន្ទភ្នំពេញ",
                style: TextStyle(
                  fontFamily: 'KH WRITHAND REGULAR',
                  fontSize: 24,
                ),
              ),
              SizedBox(height: 10),
              Text(
                "ឡានដឹកដី",
                style: TextStyle(
                  fontFamily: 'KHMEROSBATTAMBANG-REGULAR',
                  fontSize: 24,
                ),
              ),
              SizedBox(height: 10),
              Text(
                "ជីដូនជីតា",
                style: TextStyle(fontFamily: 'KHMEROSKOULEN', fontSize: 24),
              ),
              SizedBox(height: 10),
              Text(
                "នាឡិកា",
                style: TextStyle(fontFamily: 'KHMEROSMOULLIGHT', fontSize: 24),
              ),
              SizedBox(height: 50),
              Text(
                "School",
                style: TextStyle(fontFamily: 'COLLEGIATEFLF', fontSize: 24),
              ),
              SizedBox(height: 10),
              Text(
                "Royal University of Phnom Penh",
                style: TextStyle(fontFamily: 'CHILLER', fontSize: 24),
              ),
              SizedBox(height: 10),
              Text(
                "Dump truck",
                style: TextStyle(fontFamily: 'COLONNA', fontSize: 24),
              ),
              SizedBox(height: 10),
              Text(
                "Grandparents",
                style: TextStyle(fontFamily: 'HARNGTON', fontSize: 24),
              ),
              SizedBox(height: 10),
              Text(
                "Watch",
                style: TextStyle(fontFamily: 'HEATERS', fontSize: 24),
              ),
              SizedBox(height: 50),
              Text("School", style: GoogleFonts.roboto(fontSize: 24)),
              SizedBox(height: 10),
              Text(
                "Royal University of Phnom Penh",
                style: GoogleFonts.roadRage(fontSize: 24),
              ),
              SizedBox(height: 10),
              Text("Dump truck", style: GoogleFonts.sacramento(fontSize: 24)),
              SizedBox(height: 10),
              Text("Grandparents", style: GoogleFonts.mPlus1(fontSize: 24)),
              SizedBox(height: 10),
              Text("Watch", style: GoogleFonts.tacOne(fontSize: 24)),
              Container(
                margin: const EdgeInsets.all(16),
                width: double.infinity,
                height: 300,
                decoration: BoxDecoration(
                  borderRadius: BorderRadius.circular(20),
                  border: Border.all(color: Colors.black, width: 2),
                ),
                child: ClipRRect(
                  borderRadius: BorderRadius.circular(18),
                  child: Image.network(
                    "https://scontent.fpnh5-4.fna.fbcdn.net/v/t39.30808-6/565955608_1864122691653827_8235659394350862930_n.jpg?stp=cp6_dst-jpg_tt6&_nc_cat=110&ccb=1-7&_nc_sid=833d8c&_nc_eui2=AeGbA8eNAvZWLfyxmkRtTY9_5BfMTWmbwnnkF8xNaZvCeSU1oTBs54HU_xM6MkHO95yzvxhUiBYvO5Mu5UFDPd6M&_nc_ohc=zmiDzgQu59QQ7kNvwFIlSAj&_nc_oc=AdmmkateR_Bk7PHu3qWR7Y_ptv_ARfcaFihiFAVbJGrxZre7Uq7AX8Fn3A-by_Mnkhk&_nc_pt=1&_nc_zt=23&_nc_ht=scontent.fpnh5-4.fna&_nc_gid=HSbOe3vycemdaCywseBGMQ&oh=00_AfqCQsxZzB7zAPFtUb4Cc2mUs9kIjMLcWXyCiFjBDq1Mwg&oe=696644F2",
                    fit: BoxFit.cover,
                  ),
                ),
              ),
              Container(
                margin: const EdgeInsets.all(16),
                width: double.infinity,
                height: 300,
                decoration: BoxDecoration(
                  borderRadius: BorderRadius.circular(20),
                  border: Border.all(color: Colors.black, width: 2),
                ),
                child: ClipRRect(
                  borderRadius: BorderRadius.circular(18),
                  child: Image.asset(
                    "assets/images/nin1.png",
                    fit: BoxFit.cover,
                  ),
                ),
              ),
              Container(
                margin: const EdgeInsets.all(16),
                width: double.infinity,
                height: 300,
                decoration: BoxDecoration(
                  borderRadius: BorderRadius.circular(20),
                  border: Border.all(color: Colors.black, width: 2),
                ),
                child: ClipRRect(
                  borderRadius: BorderRadius.circular(18),
                  child: Image.asset(
                    "assets/images/nin2.png",
                    fit: BoxFit.cover,
                  ),
                ),
              ),
              Container(
                margin: const EdgeInsets.all(16),
                width: double.infinity,
                height: 300,
                decoration: BoxDecoration(
                  borderRadius: BorderRadius.circular(20),
                  border: Border.all(color: Colors.black, width: 2),
                ),
                child: ClipRRect(
                  borderRadius: BorderRadius.circular(18),
                  child: Image.asset(
                    "assets/images/nin3.png",
                    fit: BoxFit.cover,
                  ),
                ),
              ),
              Container(
                margin: const EdgeInsets.all(16),
                width: double.infinity,
                height: 300,
                decoration: BoxDecoration(
                  borderRadius: BorderRadius.circular(20),
                  border: Border.all(color: Colors.black, width: 2),
                ),
                child: ClipRRect(
                  borderRadius: BorderRadius.circular(18),
                  child: Image.network(
                    "https://scontent.fpnh5-1.fna.fbcdn.net/v/t39.30808-6/482959656_1669441394455292_7521441307432662637_n.jpg?_nc_cat=105&ccb=1-7&_nc_sid=a5f93a&_nc_eui2=AeGOtKiy33-njYjyVZAV_hCb4rlIjOI16vviuUiM4jXq-5plNHW6BD1wBlTtBW7dKHjP8Jg7pRNP4mHzWf8PXaTo&_nc_ohc=L0-5Ju1KCHYQ7kNvwEXbo5l&_nc_oc=Adl1zcUhG2t-dcuCi6UQfFLpxaHrVfYi0m-hxb6MsUfoCOZ6xaBsgZjpzPJVaACMKh8&_nc_pt=1&_nc_zt=23&_nc_ht=scontent.fpnh5-1.fna&_nc_gid=ntL8juYqknmNsY2sIiXAvg&oh=00_AfqrQ9ThA0L7cRxSpzrWSViDStkySZL60cOXTzw2HYgVLw&oe=696646C4",
                    fit: BoxFit.cover,
                  ),
                ),
              ),
            ],
          ),
        ),
      ),
      floatingActionButton: FloatingActionButton.extended(
        onPressed: () {},
        icon: Icon(Icons.qr_code),
        label: Text("Scan me"),
      ),
    );
  }
}
