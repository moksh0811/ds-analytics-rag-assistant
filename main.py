from src.document_loader import load_documents
from src.chunker import chunk_documents
from src.embeddings import get_embeddings
from src.vectordb import create_vector_db

from agents.query_agent import rewrite_query
from agents.retrieval_agent import retrieve_documents
from agents.answer_agent import generate_answer

documents = load_documents()
chunks = chunk_documents(documents)
embeddings = get_embeddings()

vectordb = create_vector_db(chunks, embeddings)
retriever = vectordb.as_retriever(search_kwargs={"k":5})

def run_rag_pipeline(query):

    refined = rewrite_query(query)
    docs = retrieve_documents(retriever, refined)
    answer, sources, confidence = generate_answer(refined, docs)

    return {
        "query": refined,
        "answer": answer,
        "sources": sources,
        "confidence": confidence
    }
print("Loaded docs:", len(documents))
print("Chunks:", len(chunks))