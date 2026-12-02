
import os
import re
from collections import defaultdict

from langchain_core.documents import Document
from langchain_community.retrievers import BM25Retriever
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings
from sentence_transformers import CrossEncoder


CHROMA_DIR = "./chroma_db"
COLLECTION_NAME = "university_knowledge"

BM25_K = 20
VECTOR_K = 20
FINAL_K = 4
RRF_CONSTANT = 60


embeddings = OllamaEmbeddings(
    model="qwen3-embedding:0.6b"
)

vectorstore = Chroma(
    collection_name=COLLECTION_NAME,
    persist_directory=CHROMA_DIR,
    embedding_function=embeddings
)


stored_data = vectorstore.get(
    include=["documents", "metadatas"]
)

documents = []

for content, metadata in zip(
    stored_data["documents"],
    stored_data["metadatas"]
):
    documents.append(
        Document(
            page_content=content,
            metadata=metadata or {}
        )
    )

if not documents:
    raise ValueError(
        "No indexed documents found. Upload and index PDFs first."
    )

print(f"Loaded {len(documents)} document chunks.")


bm25_retriever = BM25Retriever.from_documents(documents)
bm25_retriever.k = BM25_K

vector_retriever = vectorstore.as_retriever(
    search_kwargs={"k": VECTOR_K}
)

print("Loading Cross-Encoder model...")

reranker = CrossEncoder(
    "cross-encoder/ms-marco-MiniLM-L-6-v2"
)


def document_key(doc):
    return (
        doc.metadata.get("source", ""),
        doc.metadata.get("page", 0),
        doc.page_content
    )


def hybrid_search(question, top_k=FINAL_K):

    print("\nRunning BM25 retrieval...")
    keyword_results = bm25_retriever.invoke(question)

    print("Running vector retrieval...")
    vector_results = vector_retriever.invoke(question)

    scores = defaultdict(float)
    document_map = {}

    for results in [keyword_results, vector_results]:
        for rank, doc in enumerate(results, start=1):
            key = document_key(doc)

            scores[key] += 1 / (RRF_CONSTANT + rank)
            document_map[key] = doc

    fused_keys = sorted(
        scores.keys(),
        key=lambda key: scores[key],
        reverse=True
    )

    candidate_docs = [
        document_map[key] for key in fused_keys
    ]

    # Filter by lab sheet when explicitly requested
    match = re.search(
        r"\blab\s*sheet\s*(\d+)\b",
        question,
        re.IGNORECASE
    )

    if match:
        requested_sheet = f"lab sheet {match.group(1)}"

        candidate_docs = [
            doc for doc in candidate_docs
            if requested_sheet in os.path.basename(
                doc.metadata.get("source", "")
            ).lower()
        ]

        if not candidate_docs:
            print(f"No results found in {requested_sheet}.")
            return []

        print(f"Filtering results to: {requested_sheet}")

    if not candidate_docs:
        return []

    print(
        f"Reranking {len(candidate_docs)} candidate chunks..."
    )

    pairs = [
        (question, doc.page_content)
        for doc in candidate_docs
    ]

    rerank_scores = reranker.predict(pairs)

    print("\nReranking scores:")

    for doc, score in zip(candidate_docs, rerank_scores):
        filename = os.path.basename(
            doc.metadata.get("source", "Unknown")
        )
        page = doc.metadata.get("page", 0) + 1

        print(
            f"{filename} | Page {page} | "
            f"Score: {float(score):.4f}"
        )

    reranked_results = sorted(
        zip(candidate_docs, rerank_scores),
        key=lambda item: float(item[1]),
        reverse=True
    )

    return [
        (doc, float(score))
        for doc, score in reranked_results[:top_k]
    ]


if __name__ == "__main__":

    question = input("Ask a question: ")

    results = hybrid_search(question)

    print("\nHybrid Retrieval + Reranking Results:\n")

    for index, (doc, score) in enumerate(results, start=1):

        filename = os.path.basename(
            doc.metadata.get("source", "Unknown")
        )

        page = doc.metadata.get("page", 0) + 1

        print(f"Result {index}")
        print(f"Source: {filename}")
        print(f"Page: {page}")
        print(f"Reranking score: {score:.4f}")
        print(doc.page_content[:500])
        print("-" * 60)
