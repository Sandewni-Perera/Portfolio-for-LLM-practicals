
import matplotlib.pyplot as plt

# Actual measured retrieval latency
systems = [
    "Basic RAG",
    "Hybrid RAG + Reranking"
]

latencies = [
    0.4629,
    0.3945
]

fig, ax = plt.subplots(figsize=(9, 5))

bars = ax.bar(
    systems,
    latencies,
    width=0.5
)

ax.set_title("Retrieval Latency Comparison")
ax.set_ylabel("Average Latency (seconds)")
ax.set_ylim(0, 0.55)

ax.bar_label(
    bars,
    fmt="%.4f s",
    padding=5
)

plt.tight_layout()

plt.savefig(
    "rag_latency_comparison.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Latency chart saved successfully.")
