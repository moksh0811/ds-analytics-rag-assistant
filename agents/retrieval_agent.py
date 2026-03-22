def retrieve_documents(retriever, query):
    return retriever.invoke(query)