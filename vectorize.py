import pandas as pd
from sentence_transformers import SentenceTransformer
import pickle
import sys
import os

def execute_vectorization():
    
    
    
    
    
    
    
    input_file = 'cleaned_movies.csv'
    vector_output = 'movie_vectors.pkl'
    data_output = 'movie_data.pkl'

    
    
    print(f"Loading dataset from {input_file}...")
    
    if not os.path.exists(input_file):
        print(f"Error: '{input_file}' not found. Please ensure the data cleaning script has been executed.")
        sys.exit(1)
        
    df = pd.read_csv(input_file)
    print(f"Successfully loaded {len(df)} records.")

    
    
    
    print("Initializing SentenceTransformer model...")
    model = SentenceTransformer('all-MiniLM-L6-v2')

    
    
    
    print("Generating embeddings (this may take several minutes)...")
    
    if 'tags' not in df.columns:
        print("Error: 'tags' column missing from dataframe.")
        sys.exit(1)
        
    vectors = model.encode(df['tags'].tolist(), show_progress_bar=True)

    
    
    
    print("Serializing artifacts...")
    
    try:
        with open(vector_output, 'wb') as f:
            pickle.dump(vectors, f)
            
        with open(data_output, 'wb') as f:
            pickle.dump(df, f)
            
        print(f"Vectorization complete. Artifacts saved: '{vector_output}', '{data_output}'.")
        
    except IOError as e:
        print(f"Error saving pickle files: {e}")
        sys.exit(1)

if __name__ == "__main__":
    execute_vectorization()