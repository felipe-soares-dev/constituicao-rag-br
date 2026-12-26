from app.ingestion import load_documents, split_chunks
from app.vectorstore import save_chunks

docs = load_documents()
chunks = split_chunks(docs)
save_chunks(chunks)
print(f"{len(chunks)} chunks salvos")