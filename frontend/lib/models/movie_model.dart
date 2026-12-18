class Movie {
  final int id;
  final String title;
  final String posterPath;
  final String overview;
  final double score;
  final String year;
  final double rating;

  Movie({
    required this.id,
    required this.title,
    required this.posterPath,
    required this.overview,
    required this.score,
    required this.year,
    required this.rating,
  });

  factory Movie.fromJson(Map<String, dynamic> json) {
    return Movie(
      id: json['id'] ?? 0,
      title: json['title'] ?? 'Unknown Title',
      posterPath: json['poster_path'] ?? 'https://via.placeholder.com/150',
      overview: json['overview'] ?? 'No description available.',

      score: (json['score'] ?? 0.0).toDouble(),

      year: json['year'] ?? '????',
      rating: (json['rating'] ?? 0.0).toDouble(),
    );
  }
}
