import pickle
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity



print("Loading database...")
with open('movie_data.pkl', 'rb') as f:
    df = pickle.load(f)

with open('movie_vectors.pkl', 'rb') as f:
    vectors = pickle.load(f)



print("Loading AI Model...")
model = SentenceTransformer('all-MiniLM-L6-v2')

def search(query, top_k=5):
    """
    Takes a query string, finds the top_k most similar movies.
    """
    
    
    query_vector = model.encode([query])

    
    
    
    similarity_scores = cosine_similarity(query_vector, vectors)

    
    
    scores = similarity_scores.flatten()
    
    
    
    sorted_indices = np.argsort(scores)[::-1]

    
    print(f"\nTop matches for: '{query}'")
    print("-" * 30)
    
    for i in range(top_k):
        idx = sorted_indices[i] 
        score = scores[idx]     
        title = df.iloc[idx]['title'] 
        
        
        if score > 0.1:
            print(f"{i+1}. {title} (Score: {score:.4f})")



while True:
    user_input = input("\nEnter a movie description (or 'q' to quit): ")
    if user_input.lower() == 'q':
        break
    
    search(user_input)