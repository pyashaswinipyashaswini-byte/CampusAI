
import os
import sys
import chromadb
from pypdf import PdfReader

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from embeddings import get_embedding

# Project folders
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCUMENTS_DIR = os.path.join(BASE_DIR, "documents")
DB_DIR = os.path.join(BASE_DIR, "chroma_db")

# Create ChromaDB
client = chromadb.PersistentClient(path=DB_DIR)

collection = client.get_or_create_collection(
    name="college_documents"
)


def extract_pdf_text(file_path):
    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        text += (page.extract_text() or "") + "\n"

    return text


def chunk_text(text, chunk_size=500, overlap=100):
    words = text.split()
    chunks = []

    for i in range(0, len(words), chunk_size - overlap):
        chunk = " ".join(words[i:i + chunk_size])

        if chunk.strip():
            chunks.append(chunk)

    return chunks


def ingest_documents():
    files = [
        file for file in os.listdir(DOCUMENTS_DIR)
        if file.lower().endswith(".pdf")
    ]

    if not files:
        print("No PDF documents found!")
        return

    for filename in files:
        path = os.path.join(DOCUMENTS_DIR, filename)

        print(f"\nProcessing: {filename}")

        # Avoid retaining old chunks when re-indexing a file
        collection.delete(where={"source": filename})

        text = extract_pdf_text(path)
        chunks = chunk_text(text)

        if not chunks:
            print("No readable text found.")
            continue

        for index, chunk in enumerate(chunks):
            embedding = get_embedding(chunk)

            collection.add(
                ids=[f"{filename}_{index}"],
                documents=[chunk],
                embeddings=[embedding],
                metadatas=[{
                    "source": filename,
                    "page_chunk": index
                }]
            )

        print(f"Successfully stored {len(chunks)} chunks!")

    print("\nDocument ingestion completed!")


if __name__ == "__main__":
    ingest_documents()
