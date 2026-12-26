from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from app.config import CHROMA_DIR, COLLECTION_NAME, EMBEDDING_MODEL, OLLAMA_URL


def get_vectorstore():
    embeddings = OllamaEmbeddings(model=EMBEDDING_MODEL, base_url=OLLAMA_URL) 
    return Chroma(
        collection_name= COLLECTION_NAME,     
        embedding_function= embeddings,        
        persist_directory= str(CHROMA_DIR),    
    )


def save_chunks(chunks):
    vectorstore = get_vectorstore()
    ids = [f"chunk-{i}" for i in range(len(chunks))] 
    for start in range(0, len(chunks), 50):   # 0, 50, 100, ...
        end = start + 50                      # fim do lote
        vectorstore.add_documents(chunks[start:end], ids=ids[start:end])
        print(f"salvos até {min(end, len(chunks))}")      
    return vectorstore