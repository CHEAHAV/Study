import 'package:cloud_firestore/cloud_firestore.dart';

class FirestoreService {


  // get collection of users
  final CollectionReference users = FirebaseFirestore.instance.collection(
    'users',
  );

  // add user detail to database
  Future<void> addUserDetail(
    String uid,
    String username,
    String email,
    String password,
  ) async {
    try {
      // set generate user id
      await users.doc(uid).set({
        'user name': username,
        'email': email,
        'password': password,
      });
    } on FirebaseException catch (e) {
      throw Exception(e.message);
    }
  }

  // GET user detail from database using UID 
  Future<DocumentSnapshot<Map<String, dynamic>>> getUserDetail(String uid) {
    return FirebaseFirestore.instance.collection('users').doc(uid).get();
  }

  // delete user detail from database using UID
  Future<void> deleteUserDetail(String uid) async {
    await FirebaseFirestore.instance.collection('users').doc(uid).delete();
  }
}
