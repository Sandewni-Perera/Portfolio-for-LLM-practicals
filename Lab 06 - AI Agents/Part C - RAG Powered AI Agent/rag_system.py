
from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_chroma import Chroma


# Find the PDF and storage folders
BASE_DIR = Path(__file__).parent
PDF_PATH = BASE_DIR / "documents" / "Lab sheet 1.pdf"
DB_PATH = BASE_DIR / "chroma_db"


def create_rag_database():
    """Load the PDF, split it into chunks, and store its embeddings."""

    if not PDF_PATH.exists():
        raise FileNotFoundError(f"PDF not found: {PDF_PATH}")

    # Load the PDF
    loader = PyPDFLoader(str(PDF_PATH))
    documents = loader.load()

    # Split the document into smaller chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )
    chunks = splitter.split_documents(documents)

    # Convert text into embeddings
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Store the chunks in ChromaDB
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=str(DB_PATH)
    )

    print(f"RAG database created with {len(chunks)} chunks.")


def search_knowledge_base(question):
    """Search the university knowledge base for relevant information."""

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = Chroma(
        collection_name="langchain",
        embedding_function=embeddings,
        persist_directory=str(DB_PATH)
    )

    results = vector_store.similarity_search(question, k=3)

    if not results:
        return "No relevant information found."

    return "\n\n".join(
        document.page_content for document in results
    )


if __name__ == "__main__":
    create_rag_database()

    question = "What is the topic and which libraries are used in this practical?"
    answer = search_knowledge_base(question)

    print("\nQuestion:", question)
    print("\nRetrieved information:\n", answer)
