import 'dart:async';
import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:http/http.dart' as http;

void main() => runApp(const DeskDisplayApp());

class DeskDisplayApp extends StatefulWidget {
  const DeskDisplayApp({super.key});
  @override
  State<DeskDisplayApp> createState() => _DeskDisplayAppState();
}

class _DeskDisplayAppState extends State<DeskDisplayApp> {
  String status = "Loading...";
  String timestamp = "";

  Future<void> fetchData() async {
    try {
      final res = await http.get(Uri.parse("http://127.0.0.1:5000/data"))
          .timeout(const Duration(seconds: 3));
      final data = jsonDecode(res.body);
      setState(() {
        status = data["status"];
        timestamp = data["timestamp"];
      });
    } catch (e) {
      setState(() {
        status = "Error fetching data";
        timestamp = "";
      });
    }
  }

  @override
  void initState() {
    super.initState();
    fetchData();
    Timer.periodic(const Duration(seconds: 5), (_) => fetchData());
  }

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      debugShowCheckedModeBanner: false,
      home: Scaffold(
        backgroundColor: Colors.black,
        body: Center(
          child: Column(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              Text(status,
                  style: const TextStyle(
                      fontSize: 28, color: Colors.greenAccent, fontWeight: FontWeight.bold)),
              const SizedBox(height: 20),
              Text(timestamp, style: const TextStyle(color: Colors.grey, fontSize: 16))
            ],
          ),
        ),
      ),
    );
  }
}
