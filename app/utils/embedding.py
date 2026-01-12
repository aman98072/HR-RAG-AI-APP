from sentence_transformers import SentenceTransformer

# Pretrained embedding model load
model = SentenceTransformer("all-MiniLM-L6-v2")

def create_embeddings(chunks):
    embeddings = model.encode(chunks)  # Text → numbers
    return embeddings
