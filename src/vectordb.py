from langchain_community.vectorstores import Chroma

def create_vector_db(chunks, embeddings):
    return Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="vector_db"
    )