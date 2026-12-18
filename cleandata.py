import pandas as pd
import ast

def extract_names(text):
    
    
    
    names = []
    try:
        for item in ast.literal_eval(text):
            names.append(item['name'])
    except (ValueError, SyntaxError):
        return []
    return names

def extract_top_3_cast(text):
    
    
    
    cast_names = []
    try:
        data = ast.literal_eval(text)
        for i, item in enumerate(data):
            if i >= 3:
                break
            cast_names.append(item['name'])
    except (ValueError, SyntaxError):
        return []
    return cast_names

def fetch_director(text):
    
    
    
    directors = []
    try:
        for item in ast.literal_eval(text):
            if item['job'] == 'Director':
                directors.append(item['name'])
                break
    except (ValueError, SyntaxError):
        return []
    return directors

def execute_data_cleaning():
    
    
    
    print("Loading datasets...")
    movies = pd.read_csv('tmdb_5000_movies.csv')
    credits = pd.read_csv('tmdb_5000_credits.csv')

    
    movies = movies.merge(credits, on='title')

    
    relevant_columns = [
        'movie_id', 'title', 'overview', 'genres', 
        'keywords', 'cast', 'crew', 'vote_average', 'release_date'
    ]
    movies = movies[relevant_columns]

    print("Preprocessing data...")
    
    
    movies.dropna(inplace=True)

    
    movies['genres'] = movies['genres'].apply(extract_names)
    movies['keywords'] = movies['keywords'].apply(extract_names)
    movies['cast'] = movies['cast'].apply(extract_top_3_cast)
    movies['crew'] = movies['crew'].apply(fetch_director)

    
    movies['overview_raw'] = movies['overview'] 
    movies['overview'] = movies['overview'].apply(lambda x: x.split())

    
    
    for col in ['genres', 'keywords', 'cast', 'crew']:
        movies[col] = movies[col].apply(lambda x: [i.replace(" ", "") for i in x])

    
    movies['tags'] = (
        movies['overview'] + 
        movies['genres'] + 
        movies['keywords'] + 
        movies['cast'] + 
        movies['crew']
    )

    
    new_df = movies[['movie_id', 'title', 'tags', 'overview_raw', 'vote_average', 'release_date']].copy()
    new_df.rename(columns={'overview_raw': 'overview'}, inplace=True)

    
    new_df['tags'] = new_df['tags'].apply(lambda x: " ".join(x).lower())

    print("Saving processed data to 'cleaned_movies.csv'...")
    new_df.to_csv('cleaned_movies.csv', index=False)
    print("Data cleaning complete.")

if __name__ == "__main__":
    execute_data_cleaning()