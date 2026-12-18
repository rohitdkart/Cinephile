import 'dart:convert';
import 'package:http/http.dart' as http;
import 'package:flutter/foundation.dart';
import '../models/movie_model.dart';

class ApiService {
  static const String baseUrl = "http://10.0.2.2:8000";

  static Future<List<Movie>> searchMovies(String query) async {
    final url = Uri.parse("$baseUrl/search?q=$query");

    try {
      debugPrint("API Request: $url");

      final response = await http.get(url).timeout(const Duration(seconds: 60));

      if (response.statusCode == 200) {
        final Map<String, dynamic> data = jsonDecode(response.body);
        final List<dynamic> results = data['results'];

        return results.map((json) => Movie.fromJson(json)).toList();
      } else {
        throw Exception("Server returned status code: ${response.statusCode}");
      }
    } catch (e) {
      debugPrint("API Error: $e");

      throw Exception("Failed to fetch movies. Ensure server is running.");
    }
  }
}
