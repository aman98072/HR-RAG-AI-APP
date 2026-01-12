from app.utils.embedding import model

def retrieve_context(query, index, chunks, top_k=3):
    query_embedding = model.encode([query])  # Question embedding

    distances, indices = index.search(query_embedding, top_k)

    context = ""
    for i in indices[0]:
        context += chunks[i] + "\n"

    return context
