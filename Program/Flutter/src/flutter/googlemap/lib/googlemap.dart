import 'dart:async';
// ignore: unused_import
import 'dart:ffi';

import 'package:flutter/material.dart';
// ignore: unnecessary_import
import 'package:flutter/widgets.dart';
import 'package:google_maps_flutter/google_maps_flutter.dart';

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
    // ignore: prefer_const_constructors
    return MaterialApp(
      home: const MapScreen(),
      debugShowCheckedModeBanner: false,
    );
  }
}

class MapScreen extends StatefulWidget {
  const MapScreen({super.key});

  @override
  State<MapScreen> createState() => _MapScreenState();
}

class _MapScreenState extends State<MapScreen> {
  final Completer<GoogleMapController> _controller =
      Completer<GoogleMapController>();

  // ignore: constant_identifier_names
  static const CameraPosition _kCambodia = CameraPosition(
    target: LatLng(11.5686841, 104.890155),
    tilt: 59.440717697143555,
    zoom: 17,
  );

  static const CameraPosition _kHome = CameraPosition(
    // bearing: 192.8334901395799,
    target: LatLng(10.5442473, 104.4574773),
    tilt: 59.440717697143555,
    zoom: 18,
  );

  // ignore: unused_element
  Future<void> _gotoSchool() async {
    final GoogleMapController controller = await _controller.future;
    await controller.animateCamera(CameraUpdate.newCameraPosition(_kCambodia));
  }

  // ignore: unused_element
  Future<void> _gotoHome() async {
    final GoogleMapController controller = await _controller.future;
    await controller.animateCamera(CameraUpdate.newCameraPosition(_kHome));
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        backgroundColor: Colors.black,
        leading: const Icon(
          Icons.menu,
          color: Colors.white,
        ),
        centerTitle: true,
        title: const Text(
          "Cambodia Maps",
          style: TextStyle(fontWeight: FontWeight.bold, color: Colors.white),
        ),
        actions: [
          Align(
            child: FloatingActionButton.extended(
              backgroundColor: Colors.black,
              onPressed: _gotoSchool,
              icon: const Icon(
                Icons.fmd_good_outlined,
                color: Colors.white,
              ),
              label: const Text(''),
            ),
          ),
        ],
      ),
      body: Stack(
        children: [
          GoogleMap(
            mapType: MapType.hybrid,
            initialCameraPosition: _kCambodia,
            onMapCreated: (GoogleMapController controller) {
              _controller.complete(controller);
            },
          ),
          Align(
            alignment: Alignment.bottomLeft,
            child: Padding(
              padding: const EdgeInsets.only(left: 5, bottom: 5),
              child: FloatingActionButton.extended(
                onPressed: _gotoHome,
                label: const Text('My Home'),
                icon: const Icon(Icons.home_outlined),
              ),
            ),
          ),
        ],
      ),
    );
  }
}
