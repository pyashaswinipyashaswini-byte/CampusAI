
import os
import chromadb
import requests
from embeddings import get_embedding

# Project database location
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_DIR = os.path.join(BASE_DIR, "chroma_db")

# Connect to ChromaDB
client = chromadb.PersistentClient(path=DB_DIR)

collection = client.get_or_create_collection(
    name="college_documents"
)

OLLAMA_CHAT_URL = "http://localhost:11434/api/chat"
CHAT_MODEL = "llama3.2"


def retrieve_documents(question, top_k=3):

    if collection.count() == 0:
        return []

    query_embedding = get_embedding(question)

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"]
    )

    retrieved = []

    for i, document in enumerate(results["documents"][0]):
        metadata = results["metadatas"][0][i]

        retrieved.append({
            "text": document,
            "source": metadata.get("source", "Unknown"),
            "chunk": metadata.get("page_chunk", "Unknown")
        })

    return retrieved


def generate_answer(question):

    documents = retrieve_documents(question)

    if not documents:
        return {
            "answer": "I could not find information in the college documents. Please upload relevant documents.",
            "sources": []
        }

    context = "\n\n".join(
        [
            f"Source: {doc['source']}\nContent: {doc['text']}"
            for doc in documents
        ]
    )

    prompt = f"""
You are an AI College Assistant.

Answer the student's question using ONLY the provided college documents.

Rules:
1. Use simple and clear English.
2. Do not invent college information.
3. If the answer is not available in the documents, clearly say so.
4. Give a direct and helpful answer.

COLLEGE DOCUMENTS:
{context}

STUDENT QUESTION:
{question}
"""

    response = requests.post(
        OLLAMA_CHAT_URL,
        json={
            "model": CHAT_MODEL,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False
        },
        timeout=180
    )

    response.raise_for_status()

    answer = response.json()["message"]["content"]

    sources = list(set(doc["source"] for doc in documents))

    return {
        "answer": answer,
        "sources": sources
    }


if __name__ == "__main__":

    print("\n===== AI COLLEGE ASSISTANT =====")

    while True:

        question = input("\nAsk a college question (or type exit): ")

        if question.lower().strip() == "exit":
            print("Goodbye!")
            break

        if not question.strip():
            print("Please enter a question.")
            continue

        try:
            result = generate_answer(question)

            print("\nAI ANSWER:")
            print(result["answer"])

            print("\nSOURCES:")
            for source in result["sources"]:
                print("-", source)

        except requests.RequestException as error:
            print("Ollama connection error:", error)

        except Exception as error:
            print("Error:", error)
