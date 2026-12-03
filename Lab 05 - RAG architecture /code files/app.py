
import os
import tempfile
import streamlit as st

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_chroma import Chroma
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from hybrid_retrieval import hybrid_search


# =====================================================
# CONFIGURATION
# =====================================================

DOCS_DIR = "./documents"
CHROMA_DIR = "./chroma_db"
COLLECTION_NAME = "university_knowledge"


# =====================================================
# STREAMLIT PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="University RAG Assistant",
    page_icon="🎓",
    layout="wide"
)


# =====================================================
# CUSTOM DESIGN
# =====================================================

st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(
            135deg,
            #0F172A 0%,
            #1E1B4B 50%,
            #0F172A 100%
        );
    }

    .hero-banner {
        background: linear-gradient(
            90deg,
            #06B6D4 0%,
            #3B82F6 50%,
            #8B5CF6 100%
        );
        padding: 1.5rem 2rem;
        border-radius: 14px;
        margin-bottom: 1.5rem;
        box-shadow: 0 8px 24px rgba(59, 130, 246, 0.25);
    }

    .hero-banner h1 {
        color: #FFFFFF;
        margin: 0;
        font-size: 2rem;
        font-weight: 700;
    }

    .hero-banner p {
        color: #E0F2FE;
        margin: 0.35rem 0 0 0;
        font-size: 0.95rem;
    }

    [data-testid="stSidebar"] {
        background: linear-gradient(
            180deg,
            #1E293B 0%,
            #1E1B4B 100%
        );
        border-right: 1px solid #334155;
    }

    [data-testid="stChatMessage"] {
        background-color: rgba(30, 41, 59, 0.85);
        border: 1px solid #334155;
        border-radius: 12px;
        padding: 0.75rem 1rem;
        margin-bottom: 0.65rem;
    }

    .stButton > button {
        background: linear-gradient(
            90deg,
            #06B6D4,
            #3B82F6
        );
        color: #FFFFFF;
        border: none;
        border-radius: 8px;
        font-weight: 600;
    }

    .stButton > button:hover {
        opacity: 0.9;
        color: #FFFFFF;
    }

    .file-badge {
        background-color: rgba(6, 182, 212, 0.15);
        border-left: 3px solid #06B6D4;
        padding: 0.4rem 0.75rem;
        border-radius: 6px;
        margin-bottom: 0.4rem;
        color: #E2E8F0;
        font-size: 0.9rem;
    }
    </style>

    <div class="hero-banner">
        <h1>🎓 University RAG Assistant</h1>
        <p>
            Powered by LangChain, ChromaDB, Ollama,
            Hybrid Retrieval and Cross-Encoder Reranking
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# =====================================================
# LOAD PDF DOCUMENTS
# =====================================================

def load_pdf_pages(file_path, source_name):

    pages = []

    import fitz

    with fitz.open(file_path) as pdf:

        for page_index, page in enumerate(pdf):

            text = page.get_text("text")

            if text.strip():

                pages.append(
                    Document(
                        page_content=text,
                        metadata={
                            "source": source_name,
                            "page": page_index
                        }
                    )
                )

    return pages


# =====================================================
# CHROMADB CONNECTION
# =====================================================

@st.cache_resource
def get_vectorstore():

    embeddings = OllamaEmbeddings(
        model="qwen3-embedding:0.6b"
    )

    return Chroma(
        collection_name=COLLECTION_NAME,
        persist_directory=CHROMA_DIR,
        embedding_function=embeddings
    )


# =====================================================
# LOAD LANGUAGE MODEL
# =====================================================

@st.cache_resource
def get_llm():

    return ChatOllama(
        model="llama3.2:3b",
        temperature=0
    )


# =====================================================
# FORMAT RETRIEVED DOCUMENTS
# =====================================================

def format_docs(docs):

    formatted_docs = []

    for doc in docs:

        filename = os.path.basename(
            doc.metadata.get("source", "Unknown")
        )

        page = doc.metadata.get("page", 0) + 1

        formatted_docs.append(
            f"[Source: {filename}, Page: {page}]\n"
            f"{doc.page_content}"
        )

    return "\n\n".join(formatted_docs)


# =====================================================
# GET SOURCE REFERENCES
# =====================================================

def get_source_references(docs):

    sources = []

    for doc in docs:

        filename = os.path.basename(
            doc.metadata.get("source", "Unknown")
        )

        page = doc.metadata.get("page", 0) + 1

        reference = f"{filename} — Page {page}"

        if reference not in sources:
            sources.append(reference)

    return sources


# =====================================================
# INITIALIZE MODELS
# =====================================================

vectorstore = get_vectorstore()
llm = get_llm()


# =====================================================
# CHAT PROMPT
# =====================================================

prompt_template = ChatPromptTemplate.from_template(
    """
    You are a helpful university assistant.

    Answer the question using ONLY the provided context.

    Do not use outside knowledge.

    Include document names and page numbers when
    referencing information.

    If the answer is not available in the context,
    clearly state that you cannot find the information
    in the provided documents.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """
)


# =====================================================
# SIDEBAR - KNOWLEDGE BASE
# =====================================================

with st.sidebar:

    st.header("🎓 Knowledge Base")

    uploaded_files = st.file_uploader(
        "Add university PDFs",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button(
        "Index Uploaded PDFs",
        disabled=not uploaded_files,
        use_container_width=True
    ):

        os.makedirs(DOCS_DIR, exist_ok=True)

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )

        total_chunks = 0

        with st.spinner("Processing and indexing PDFs..."):

            for uploaded_file in uploaded_files:

                filename = os.path.basename(
                    uploaded_file.name
                )

                save_path = os.path.join(
                    DOCS_DIR,
                    filename
                )

                file_bytes = uploaded_file.getvalue()

                with open(save_path, "wb") as file:
                    file.write(file_bytes)

                tmp_path = None

                try:

                    with tempfile.NamedTemporaryFile(
                        delete=False,
                        suffix=".pdf"
                    ) as tmp:

                        tmp.write(file_bytes)
                        tmp_path = tmp.name

                    pages = load_pdf_pages(
                        tmp_path,
                        filename
                    )

                    chunks = splitter.split_documents(
                        pages
                    )

                    if chunks:

                        vectorstore.add_documents(chunks)

                        total_chunks += len(chunks)

                finally:

                    if (
                        tmp_path is not None
                        and os.path.exists(tmp_path)
                    ):
                        os.remove(tmp_path)

        st.success(
            f"Indexed {total_chunks} chunks "
            f"from {len(uploaded_files)} PDF file(s)."
        )

        st.warning(
            "Restart the app after indexing so BM25 "
            "retrieval includes the newly uploaded PDFs."
        )

    st.divider()

    st.subheader("Indexed Files")

    if os.path.exists(DOCS_DIR):

        pdf_files = [
            filename
            for filename in os.listdir(DOCS_DIR)
            if filename.lower().endswith(".pdf")
        ]

        if pdf_files:

            for pdf in sorted(pdf_files):

                st.markdown(
                    f'<div class="file-badge">{pdf}</div>',
                    unsafe_allow_html=True
                )

        else:

            st.write("No PDFs in documents folder yet.")

    else:

        st.write("No PDFs in documents folder yet.")

    st.divider()

    if st.button(
        "Clear Chat History",
        use_container_width=True
    ):

        st.session_state.messages = []
        st.rerun()


# =====================================================
# CHAT HISTORY
# =====================================================

if "messages" not in st.session_state:

    st.session_state.messages = []


for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message.get("sources"):

            st.markdown("**Retrieved sources:**")

            for source in message["sources"]:
                st.write(f"- {source}")


# =====================================================
# CHAT INPUT AND HYBRID RAG RESPONSE
# =====================================================

user_question = st.chat_input(
    "Ask a question about your uploaded university PDFs...",
    key="university_chat_input"
)


if user_question:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_question
        }
    )

    with st.chat_message("user"):
        st.markdown(user_question)

    with st.chat_message("assistant"):

        with st.spinner(
            "Searching documents and reranking results..."
        ):

            try:

                # Hybrid retrieval:
                # BM25 + Vector Search + RRF + Cross-Encoder
                results = hybrid_search(user_question)

                retrieved_docs = [
                    doc for doc, score in results
                ]

                if retrieved_docs:

                    # Prepare retrieved context
                    context = format_docs(
                        retrieved_docs
                    )

                    # Generate answer
                    response = (
                        prompt_template
                        | llm
                        | StrOutputParser()
                    ).invoke(
                        {
                            "context": context,
                            "question": user_question
                        }
                    )

                    sources = get_source_references(
                        retrieved_docs
                    )

                    st.markdown(response)

                    st.markdown("**Retrieved sources:**")

                    for source in sources:
                        st.write(f"- {source}")

                else:

                    response = (
                        "I could not find relevant information "
                        "in the indexed documents."
                    )

                    sources = []

                    st.warning(response)

            except Exception as error:

                response = (
                    f"An error occurred while processing "
                    f"your question: {error}"
                )

                sources = []

                st.error(response)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response,
            "sources": sources
        }
    )
