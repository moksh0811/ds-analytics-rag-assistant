import os
from langchain_community.document_loaders import TextLoader

def load_documents(data_path="data"):
    docs = []

    for root, dirs, files in os.walk(data_path):
        for file in files:
            if file.endswith(".txt"):
                path = os.path.join(root, file)
                loader = TextLoader(path)
                loaded = loader.load()

                for d in loaded:
                    d.metadata["source"] = file

                docs.extend(loaded)

    return docs