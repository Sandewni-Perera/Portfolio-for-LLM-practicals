
import json
import time
import statistics

from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma

from hybrid_retrieval import hybrid_search


# Configuration
DATASET_FILE = "evaluation_dataset.json"
CHROMA_DIR = "./chroma_db"
COLLECTION_NAME = "university_knowledge"
TOP_K = 5


# Load evaluation dataset
with open(DATASET_FILE, "r", encoding="utf-8") as file:
    evaluation_data = json.load(file)


# Connect to ChromaDB
embeddings = OllamaEmbeddings(
    model="qwen3-embedding:0.6b"
)

vectorstore = Chroma(
    collection_name=COLLECTION_NAME,
    persist_directory=CHROMA_DIR,
    embedding_function=embeddings
)

basic_retriever = vectorstore.as_retriever(
    search_kwargs={"k": TOP_K}
)


def calculate_recall_at_5(results, relevant_source):
    """
    Binary document-level Recall@5.
    Returns 1 if the relevant source appears in the top 5,
    otherwise 0.
    """
    for doc in results[:TOP_K]:
        source = doc.metadata.get("source", "")

        if source.lower() == relevant_source.lower():
            return 1

    return 0


def calculate_mrr(results, relevant_source):
    """
    Reciprocal rank of the first result from
    the relevant source.
    """
    for rank, doc in enumerate(results, start=1):
        source = doc.metadata.get("source", "")

        if source.lower() == relevant_source.lower():
            return 1 / rank

    return 0


def evaluate_system(system_name, retrieval_function):

    recalls = []
    reciprocal_ranks = []
    latencies = []

    print(f"\nEvaluating {system_name}")
    print("=" * 60)

    for item in evaluation_data:

        question = item["question"]
        relevant_source = item["relevant_source"]

        start_time = time.perf_counter()

        results = retrieval_function(question)

        latency = time.perf_counter() - start_time

        recall = calculate_recall_at_5(
            results,
            relevant_source
        )

        mrr = calculate_mrr(
            results,
            relevant_source
        )

        recalls.append(recall)
        reciprocal_ranks.append(mrr)
        latencies.append(latency)

        print(f"\nQuestion {item['id']}: {question}")
        print(f"Relevant source: {relevant_source}")
        print(f"Recall@5: {recall}")
        print(f"MRR: {mrr:.4f}")
        print(f"Latency: {latency:.4f} seconds")

    return {
        "system": system_name,
        "recall_at_5": statistics.mean(recalls),
        "mrr": statistics.mean(reciprocal_ranks),
        "average_latency": statistics.mean(latencies)
    }


# Basic RAG retrieval
def basic_retrieval(question):
    return basic_retriever.invoke(question)


# Hybrid RAG retrieval
def hybrid_retrieval(question):
    results = hybrid_search(
        question,
        top_k=TOP_K
    )

    return [
        doc for doc, score in results
    ]


# Run evaluations
basic_results = evaluate_system(
    "Basic RAG",
    basic_retrieval
)

hybrid_results = evaluate_system(
    "Hybrid RAG with Reranking",
    hybrid_retrieval
)


# Display comparison
print("\n\nFINAL EVALUATION COMPARISON")
print("=" * 70)

print(
    f"{'Metric':<25}"
    f"{'Basic RAG':<20}"
    f"{'Hybrid RAG':<20}"
)

print("-" * 70)

metrics = [
    ("Recall@5", "recall_at_5"),
    ("MRR", "mrr"),
    ("Average latency (s)", "average_latency")
]

for label, key in metrics:

    print(
        f"{label:<25}"
        f"{basic_results[key]:<20.4f}"
        f"{hybrid_results[key]:<20.4f}"
    )


# Save results
with open(
    "evaluation_results.json",
    "w",
    encoding="utf-8"
) as file:

    json.dump(
        {
            "basic_rag": basic_results,
            "hybrid_rag": hybrid_results
        },
        file,
        indent=4
    )

print("\nResults saved to evaluation_results.json")
