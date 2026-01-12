import faiss
import numpy as np

def create_faiss_index(embeddings): # receiving text tembedding
    dimension = embeddings.shape[1]   # Vector size (e.g. 384)
    index = faiss.IndexFlatL2(dimension)  # Distance method / exact nearest neighbor search using Euclidean distance for dense embeddings
    index.add(np.array(embeddings))   # Embeddings store / 
    return index
