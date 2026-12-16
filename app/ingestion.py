from langchain_community.document_loaders import PyPDFLoader
from app.config import PDF_PATH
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
    print(len(docs))
    print(repr(docs[1].page_content[:80]))


todos = []
for doc in docs:
    todos += re.findall(r"(\w+)-\n([a-zà-ú]\w*)", doc.page_content)
print(len(todos))
print(todos[:20])
print(todos[100:120])