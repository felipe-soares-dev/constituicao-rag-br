from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama
from app.config import CHAT_MODEL, OLLAMA_URL, TEMPERATURE
from app.retriever import get_retriever, format_docs

SYSTEM_PROMPT = """
Você é um jurista especialista na Constituição Federal de 1988.

Regras:
- Responda em português, usando somente o contexto abaixo.
- Cite o artigo de onde tirou a resposta (ex.: Art. 5º).
- Se a resposta não estiver no contexto, diga que não a encontrou nos trechos consultados e não invente.

Contexto:
{context}
"""

prompt = ChatPromptTemplate.from_messages([
    ("system", SYSTEM_PROMPT),   # regras + trechos
    ("human", "{question}"),     # pergunta do usuário
])

def ask(question):
    docs = get_retriever().invoke(question)          # busca os trechos
    llm = ChatOllama(model=CHAT_MODEL, base_url=OLLAMA_URL,
                     temperature=TEMPERATURE, num_ctx=4096)  # num_ctx = janela de contexto
    chain = prompt | llm                             # o prompt preenchido vai para o modelo
    response = chain.invoke({"context": format_docs(docs), "question": question})
    return response.content  