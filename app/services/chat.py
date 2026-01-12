from app.utils.helpers import load_pdf, split_text
from app.utils.embedding import create_embeddings
from app.utils.vector_store import create_faiss_index
from app.utils.rag_pipeline import retrieve_context
from app.prompts.hr_policy import build_prompt
from app.core.llm import llmResponse

# Load & prepare data ONCE
text = load_pdf("storage/employee-promotion-policy.pdf")
chunks = split_text(text)
embeddings = create_embeddings(chunks)
index = create_faiss_index(embeddings)

def chatBot(query):
    context = retrieve_context(query, index, chunks)
    # print('context : ', context)
    prompt = build_prompt(context, query)
    result = llmResponse(prompt)

    return {"answer": result}
