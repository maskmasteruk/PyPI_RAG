print("Loading Document Splitter")
from langchain_text_splitters import RecursiveCharacterTextSplitter

def get_chunks(documents, chunk_size=1000, chunk_overlap=200):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )

    chunks = text_splitter.split_documents(documents)
    return chunks

print("Loaded Document Splitter")
