
import requests

OLLAMA_URL = "http://localhost:11434/api/embeddings"

EMBED_MODEL = "nomic-embed-text"


def get_embedding(text):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": EMBED_MODEL,
            "prompt": text
        },
        timeout=120
    )

    response.raise_for_status()

    return response.json()["embedding"]


if __name__ == "__main__":
    result = get_embedding("What courses does my college offer?")
    print("Embedding generated successfully!")
    print("Vector dimensions:", len(result))
