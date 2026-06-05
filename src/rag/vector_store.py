print("Loading Vector Store")
from langchain_community.vectorstores import FAISS

def get_vector_store(chunks, embeddings):
    return FAISS.from_documents(
        documents=chunks,
        embedding=embeddings
    )

def load_vector_store(faiss_index, embeddings):
    return FAISS.load_local(
        faiss_index,
        embeddings,
        allow_dangerous_deserialization=True
    )

def save_vector(faiss_index, vector_store):
    vector_store.save_local(faiss_index)

print("Loaded Vector Store")
