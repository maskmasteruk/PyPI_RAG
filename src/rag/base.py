print("Loading Base")
from rag import document_splitter, document_loaders, generate_embeddings, vector_store, file_util
embeddings_model = generate_embeddings.list_embeddings_model()
vector_stores = {}

def create_vector(file_path = r"D:\IdeaProjects\EducationalVideoGeneration\samples\download.pdf"):
    file_hash = file_util.get_file_hash(file_path)
    if file_hash in vector_stores:
        return vector_stores[file_hash]
    documents = document_loaders.load_from_file_path(file_path)
    chunks = document_splitter.get_chunks(documents)
    embeddings = generate_embeddings.get_embeddings(model=embeddings_model[0])
    vs = vector_store.get_vector_store(chunks, embeddings)
    vector_stores[file_hash] = {
        "vector_store": vs,
        "embeddings": embeddings_model[0],
        "retriever": vs.as_retriever(
            search_type="similarity",
            search_kwargs={"k": 4}
        )
    }
    return file_hash

def search_in_vector_store(query, file_hash):
    if file_hash not in vector_stores:
        return None
    vs = vector_stores[file_hash]
    return vs["retriever"].invoke(query)

print("Loaded Base")
