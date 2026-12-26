from langchain_community.document_loaders import PyPDFLoader
from app.config import CHUNK_SIZE, CHUNK_OVERLAP, PDF_PATH
from langchain_text_splitters import RecursiveCharacterTextSplitter
import re

#remove cabeçalho
def remove_header(docs):
    for doc in docs:

        #pular primeiro cabeçalho
        label = doc.metadata['page_label']
        if label == "11":
            continue

        #separa as linhas e seleciona a primeira
        text = doc.page_content
        lines = text.splitlines()
        line = lines[0]

        #se não comeca ou termine com o label
        if not (line.startswith(label) or line.endswith(label)):
            print("cabeçalho inesperado na página ",label)
            continue

        #remove o cabeçalho
        new_text = "\n".join(lines[1:])
        doc.page_content = new_text
    return docs 

def strip_line_ends(docs):
    for doc in docs:
        lines = doc.page_content.splitlines()
        new_text = []
        for text_line in lines:
            new_text.append(text_line.rstrip())
        doc.page_content = "\n".join(new_text)
    return docs

def fix_hyphenation(docs):
    for doc in docs:
        doc.page_content = re.sub(r"(\w+)-\n([a-zà-ú]\w*)", r"\1\2", doc.page_content)
    return docs

def normalize_spaces(docs):
    for doc in docs:
        doc.page_content = doc.page_content.replace("\xa0"," ")
    return docs

def fix_ordinals(docs):
    for doc in docs:
        doc.page_content = re.sub( r"(\d)o\b" , r"\1º" , doc.page_content )
    return docs

def split_chunks(docs):
    splitter = RecursiveCharacterTextSplitter(chunk_size=CHUNK_SIZE, chunk_overlap=CHUNK_OVERLAP)
    chunks = splitter.split_documents(docs)
    return add_article_metadata(chunks)

def add_article_metadata(chunks):
    current_article = "Preâmbulo"
    for chunk in chunks:
        matches = re.findall(r"Art\. (\d+)", chunk.page_content)
        if matches:
            current_article = matches[-1]
        chunk.metadata["artigo"] = current_article
    return chunks

def load_documents():
    loader = PyPDFLoader(PDF_PATH)
    docs = loader.load()
    docs = docs[10:]
    docs = remove_header(docs)
    docs = strip_line_ends(docs)
    docs = fix_hyphenation(docs)
    docs = normalize_spaces(docs)
    docs = fix_ordinals(docs)
    return docs


if __name__ == "__main__":
    docs = load_documents()
    