import os
import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI
import cleandata
import vectorize
import requests
import pickle
from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import pandas as pd

load_dotenv()



if not os.path.exists('movie_vectors.pkl') or not os.path.exists('movie_data.pkl'):
    print("System: First time setup detected.")

    if not os.path.exists('data/tmdb_5000_movies.csv'):
        raise FileNotFoundError("Critical Error: Raw CSV files not found in 'data/' folder.")
    
    cleandata.execute_cleaning()
    vectorize.execute_vectorization()

else:
    print("System: Data found. Skipping setup.")



app = FastAPI()

print("Initializing Cinephile AI Server...")


try:
    print("Loading Movie Data...")
    with open('movie_data.pkl', 'rb') as f:
        df = pickle.load(f)
    print(f"--> Success! Loaded {len(df)} movies.")
except FileNotFoundError:
    print("Error: movie_data.pkl not found")


try:
    print("Loading Vectors...")
    with open('movie_vectors.pkl', 'rb') as f:
        vectors = pickle.load(f)
    print("--> Success! Vectors loaded.")
except FileNotFoundError:
    print("Error: movie_vectors.pkl not found.")


print("Loading AI Model....")
model = SentenceTransformer('all-MiniLM-L6-v2')
print("--> Success! Model loaded.")

print("SERVER READY! Waiting for requests...")


@app.get("/")
def health_check():
    
    
    
    return {
        "status": "active",
        "service": "Cinephile AI Backend",
        "version": "1.0",
        "movies_in_db": len(df)
    }


TMDB_API_KEY = os.getenv("TMDB_API_KEY")

def fetch_poster(movie_id):
    
    
    
    
    if not TMDB_API_KEY:
        return "https://via.placeholder.com/500x750?text=No+Poster"

    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={TMDB_API_KEY}&language=en-US"
    try:
        data = requests.get(url).json()
        full_path = "https://image.tmdb.org/t/p/w342/" + data['poster_path']
        return full_path
    except Exception:
        return "https://via.placeholder.com/500x750?text=No+Poster"


@app.get("/search")
def search_movies(q: str):
    
    
    
    
    
    
    if not q:
        return {"error": "Query is empty. Please try again."}

    
    query_vector = model.encode([q])

    
    similarity_scores = cosine_similarity(query_vector, vectors)

    
    scores = similarity_scores.flatten()
    
    
    sorted_indices = np.argsort(scores)[::-1][:5]

    results = []
    for idx in sorted_indices:
        movie = df.iloc[idx]
        score = scores[idx]

        
        poster_url = fetch_poster(movie['movie_id'])

        
        overview_text = movie['overview']
        if str(overview_text) == 'nan':
            overview_text = "No description available."

        
        try:
            rating = float(movie['vote_average'])
        except (ValueError, TypeError):
            rating = 0.0

        
        release_date = movie['release_date']
        if str(release_date) == 'nan':
            release_date = "Unknown"
        
        
        year_str = str(release_date).split("-")[0]

        results.append({
            "id": int(movie['movie_id']),
            "title": movie['title'],
            "score": round(float(score), 2),
            "poster_path": poster_url,
            "overview": overview_text,
            "rating": rating,
            "year": year_str
        })

    return {"query": q, "results": results}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)