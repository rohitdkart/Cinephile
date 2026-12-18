import 'package:flutter/material.dart';
import '../models/movie_model.dart';

class DetailsScreen extends StatelessWidget {
  final Movie movie;

  const DetailsScreen({super.key, required this.movie});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFF121212),
      appBar: AppBar(backgroundColor: Colors.transparent, elevation: 0),
      body: SingleChildScrollView(
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Center(
              child: ClipRRect(
                borderRadius: BorderRadius.circular(16),
                child: Image.network(
                  movie.posterPath,
                  height: 400,
                  fit: BoxFit.cover,

                  errorBuilder: (context, error, stackTrace) =>
                      const Icon(Icons.movie, size: 100, color: Colors.grey),
                ),
              ),
            ),

            const SizedBox(height: 24),

            Padding(
              padding: const EdgeInsets.symmetric(horizontal: 20.0),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    movie.title,
                    style: const TextStyle(
                      fontSize: 28,
                      fontWeight: FontWeight.bold,
                      color: Colors.white,
                    ),
                  ),

                  const SizedBox(height: 12),

                  Row(
                    children: [
                      _buildTag(movie.year),
                      const SizedBox(width: 10),
                      _buildTag("⭐ ${movie.rating}"),
                      const SizedBox(width: 10),

                      _buildTag(
                        "Match: ${(movie.score * 100).toInt()}%",
                        color: Colors.redAccent,
                      ),
                    ],
                  ),

                  const SizedBox(height: 24),

                  const Text(
                    "Plot Summary",
                    style: TextStyle(
                      fontSize: 18,
                      fontWeight: FontWeight.bold,
                      color: Colors.grey,
                    ),
                  ),

                  const SizedBox(height: 8),

                  Text(
                    movie.overview,
                    style: const TextStyle(
                      fontSize: 16,
                      height: 1.5,
                      color: Colors.white70,
                    ),
                  ),

                  const SizedBox(height: 50),
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }

  Widget _buildTag(String text, {Color color = const Color(0xFF333333)}) {
    final isDefaultColor = color == const Color(0xFF333333);

    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
      decoration: BoxDecoration(
        color: isDefaultColor ? Colors.grey[850] : color.withValues(alpha: 0.2),
        borderRadius: BorderRadius.circular(20),

        border: !isDefaultColor ? Border.all(color: color) : null,
      ),
      child: Text(
        text,
        style: TextStyle(
          color: isDefaultColor ? Colors.white : color,
          fontWeight: FontWeight.bold,
        ),
      ),
    );
  }
}
