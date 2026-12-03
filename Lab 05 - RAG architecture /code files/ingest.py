
import os
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings

DOCUMENTS_DIR = "documents"
CHROMA_DIR = "chroma_db"

embeddings = OllamaEmbeddings(model="qwen3-embedding:0.6b")

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

documents = []

for pdf_file in Path(DOCUMENTS_DIR).glob("*.pdf"):
    loader = PyPDFLoader(str(pdf_file))
    documents.extend(loader.load())

if not documents:
    print("No PDF documents found in the documents folder.")
else:
    chunks = splitter.split_documents(documents)

    Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=CHROMA_DIR,
        collection_name="university_knowledge"
    )

    print(f"Successfully indexed {len(chunks)} document chunks.")
