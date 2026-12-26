from app.vectorstore import get_vectorstore
from app.config import TOP_K


def get_retriever():
    return get_vectorstore().as_retriever(search_kwargs={"k": TOP_K})  # objeto que busca os k melhores


def format_docs(docs):
    parts = []
    for doc in docs:
        article = doc.metadata["artigo"]
        block = f"[Art. {article}]\n{doc.page_content}"
        parts.append(block)                     
    return "\n\n".join(parts)  