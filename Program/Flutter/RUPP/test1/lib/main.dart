import 'package:flutter/material.dart';

void main() {
  runApp(MyApp());
}

class MyApp extends StatelessWidget {
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(home: HomeScreen(), debugShowCheckedModeBanner: false);
  }
}

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        backgroundColor: Colors.grey[300],
        title: Text('Image'),
        centerTitle: true,
        actions: [IconButton(onPressed: () {}, icon: Icon(Icons.search))],
      ),
      drawer: Drawer(),
      body: SingleChildScrollView(
        child: Center(
          child: Column(
            children: [
              Container(
                margin: EdgeInsets.only(top: 20),
                height: 300,
                width: 300,
                decoration: BoxDecoration(
                  color: Colors.blue,
                  borderRadius: BorderRadius.circular(20),
                  border: Border.all(color: Colors.black, width: 4),
                ),
                child: ClipRRect(
                  borderRadius: BorderRadius.circular(20),
                  child: Image.network(
                    "https://scontent.fpnh2-2.fna.fbcdn.net/v/t39.30808-6/615146519_122174628818606590_3504084911527337866_n.jpg?_nc_cat=109&ccb=1-7&_nc_sid=aa7b47&_nc_eui2=AeHd__zF-3faIM-AxzLa-e89ZvwjDVbAlHlm_CMNVsCUef-b3pLtkGGilZ2AfeL9Ecf6CnhnUSRs9tirh7QDntqW&_nc_ohc=wLLwwtjCtzEQ7kNvwHlOmWt&_nc_oc=AdnzzJrfVAaCjUBrXRAmm3wPwnoU176wlEQFu56S4nK0t-deevBnNfsy3YaOm2dHZMk&_nc_pt=1&_nc_zt=23&_nc_ht=scontent.fpnh2-2.fna&_nc_gid=DOImp3UOURPq9HFsmmhs6w&oh=00_AfqhG-VVFPeDvS5s4CZdNuAw0V5wzaDKcYnBW5Y98AaXeQ&oe=696AB3EA",
                    fit: BoxFit.cover,
                  ),
                ),
              ),
              SizedBox(height: 20),
              Container(
                height: 300,
                width: 300,
                decoration: BoxDecoration(
                  color: Colors.blue,
                  borderRadius: BorderRadius.circular(20),
                  border: Border.all(color: Colors.black, width: 4),
                ),
                child: ClipRRect(
                  borderRadius: BorderRadius.circular(20),
                  child: Image.network(
                    "https://scontent.fpnh2-1.fna.fbcdn.net/v/t39.30808-6/615072865_1438987501350337_6950627214852554800_n.jpg?_nc_cat=100&ccb=1-7&_nc_sid=833d8c&_nc_eui2=AeHrSh1CVc9NFqdoCfNKnTaqQA9oEsPpI1ZAD2gSw-kjVuMSQvAlVqUC4Fo-catgc8FlAn-bv_y-zDMM98HXU4KJ&_nc_ohc=JYQ9cLrt1osQ7kNvwHrTYsE&_nc_oc=Adm22meFxKMDNgZdSPePm_fV9sdozX3IanxPFo2Xk8SbG0Eh6rdyEDpHdT6MnflWqNA&_nc_pt=1&_nc_zt=23&_nc_ht=scontent.fpnh2-1.fna&_nc_gid=tqKcRjQglajQXVy3DlIKzg&oh=00_AfpV7IDR_EkI6e04XCHIrTfutCDm7ggVHs7FOZ0MJ5p75Q&oe=696AC036",
                    fit: BoxFit.cover,
                  ),
                ),
              ),
              SizedBox(height: 20),
              Container(
                height: 300,
                width: 300,
                decoration: BoxDecoration(
                  color: Colors.blue,
                  borderRadius: BorderRadius.circular(20),
                  border: Border.all(color: Colors.black, width: 4),
                ),
                child: ClipRRect(
                  borderRadius: BorderRadius.circular(20),
                  child: Image.network(
                    "https://scontent.fpnh2-1.fna.fbcdn.net/v/t39.30808-6/614208230_858524207065687_7129420935435811140_n.jpg?_nc_cat=104&ccb=1-7&_nc_sid=833d8c&_nc_eui2=AeH2-XHHRLj1z0iVvucfSHmzU3TrG7eUfiNTdOsbt5R-IwLIb37Jv1-knAw_avBd7Lmbbh7_-X7jdPzr-1uXSdME&_nc_ohc=Q2comXmW2NYQ7kNvwGv25ne&_nc_oc=Adk8zSPfJk0EE9h6DWPtXHgNAAxnFyPh4lEXCnlOiiUlOo7r3UqOzaNNw1fdjG84GnA&_nc_pt=1&_nc_zt=23&_nc_ht=scontent.fpnh2-1.fna&_nc_gid=apktp7DMLe3I4beXIqEIew&oh=00_AfpSJKVKsIle7xMQoUp9ZNVrLNaK-JtLZrWCvVzsBlAZDQ&oe=696AB2D2",
                    fit: BoxFit.cover,
                  ),
                ),
              ),
              SizedBox(height: 20),
            ],
          ),
        ),
      ),
    );
  }
}
