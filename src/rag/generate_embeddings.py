print("Loading Embedding Generator")
from langchain_huggingface import HuggingFaceEmbeddings


def list_embeddings_model():
    return [
        "sentence-transformers/all-MiniLM-L6-v2",
        "BAAI/bge-small-en-v1.5",
        "sentence-transformers/all-mpnet-base-v2"
    ]

def get_embeddings(model):
    return HuggingFaceEmbeddings(
        model_name=model,
        encode_kwargs={'normalize_embeddings': True}
    )

print("Loaded Embedding Generator")
