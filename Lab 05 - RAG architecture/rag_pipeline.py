
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_core.prompts import ChatPromptTemplate

CHROMA_DIR = "chroma_db"

embeddings = OllamaEmbeddings(model="qwen3-embedding:0.6b")

vectorstore = Chroma(
    collection_name="university_knowledge",
    persist_directory=CHROMA_DIR,
    embedding_function=embeddings
)

retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

llm = ChatOllama(model="llama3.2:3b", temperature=0)

prompt = ChatPromptTemplate.from_template("""
Answer the question using only the provided context.
If the answer is not available in the context, say you cannot
find the information in the documents.

Context:
{context}

Question:
{question}
""")

def ask_question(question):
    documents = retriever.invoke(question)

    context = "\n\n".join(
        document.page_content for document in documents
    )

    response = (prompt | llm).invoke({
        "context": context,
        "question": question
    })

    return response.content

if __name__ == "__main__":
    question = input("Ask a question about your documents: ")
    print("\nAnswer:")
    print(ask_question(question))
