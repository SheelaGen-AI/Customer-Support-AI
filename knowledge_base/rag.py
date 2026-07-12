import os
import faiss
import pickle
import numpy as np

from openai import OpenAI
from config import (
    OPENAI_API_KEY,
    OPENAI_MODEL,
    EMBEDDING_MODEL,
    FAISS_INDEX_PATH,
    CONFIDENCE_THRESHOLD,
)

# -----------------------------
# OpenAI Client
# -----------------------------

client = OpenAI(api_key=OPENAI_API_KEY)

# -----------------------------
# Load Documents
# -----------------------------

def load_documents(folder_path: str):

    documents = []

    for file_name in os.listdir(folder_path):

        if file_name.endswith(".txt"):

            file_path = os.path.join(folder_path, file_name)

            with open(file_path, "r", encoding="utf-8") as file:
                documents.append(
                    {
                        "file_name": file_name,
                        "content": file.read()
                    }
                )

    return documents


# -----------------------------
# Split Documents
# -----------------------------

def split_documents(documents, chunk_size=500):

    chunks = []

    for document in documents:

        text = document["content"]

        for i in range(0, len(text), chunk_size):

            chunks.append(
                {
                    "file_name": document["file_name"],
                    "text": text[i:i + chunk_size]
                }
            )

    return chunks


# -----------------------------
# Generate Embedding
# -----------------------------

def generate_embedding(text: str):

    response = client.embeddings.create(
        model=EMBEDDING_MODEL,
        input=text
    )

    return response.data[0].embedding


# -----------------------------
# Build Vector Store
# -----------------------------

def build_vector_store(chunks):

    embeddings = []
    metadata = []

    for chunk in chunks:

        embeddings.append(generate_embedding(chunk["text"]))
        metadata.append(chunk)

    embeddings = np.array(
        embeddings,
        dtype="float32"
    )

    index = faiss.IndexFlatL2(
        embeddings.shape[1]
    )

    index.add(embeddings)

    os.makedirs(
        FAISS_INDEX_PATH,
        exist_ok=True
    )

    faiss.write_index(
        index,
        os.path.join(
            FAISS_INDEX_PATH,
            "index.faiss"
        )
    )

    with open(
        os.path.join(
            FAISS_INDEX_PATH,
            "metadata.pkl"
        ),
        "wb"
    ) as file:

        pickle.dump(metadata, file)

    print("FAISS Index Created Successfully")
    print(f"Total Chunks : {len(chunks)}")


# -----------------------------
# Load Vector Store
# -----------------------------

def load_vector_store():

    index = faiss.read_index(
        os.path.join(
            FAISS_INDEX_PATH,
            "index.faiss"
        )
    )

    with open(
        os.path.join(
            FAISS_INDEX_PATH,
            "metadata.pkl"
        ),
        "rb"
    ) as file:

        metadata = pickle.load(file)

    return index, metadata


# -----------------------------
# Search Knowledge Base
# -----------------------------

def search_knowledge_base(question: str, top_k=3):

    index, metadata = load_vector_store()

    question_embedding = generate_embedding(question)

    question_embedding = np.array(
        [question_embedding],
        dtype="float32"
    )

    distances, indices = index.search(
        question_embedding,
        top_k
    )

    results = []

    for idx in indices[0]:

        if idx != -1:
            results.append(metadata[idx])

    return {
        "results": results,
        "confidence": float(distances[0][0])
    }


# -----------------------------
# Generate AI Response
# -----------------------------

# -----------------------------
# Generate AI Response
# -----------------------------

def generate_response(question: str):

    search_result = search_knowledge_base(question)

    context = "\n\n".join(
        chunk["text"]
        for chunk in search_result["results"]
    )

    prompt = f"""
You are an AI Customer Support Assistant for an Electronics Retail Company.

Use ONLY the information provided in the Context.

If the answer is clearly available in the Context:
- Answer professionally.
- Be concise.

If the answer is NOT available in the Context, reply with EXACTLY this sentence:

NOT_FOUND_IN_KNOWLEDGE_BASE

Context:
{context}

Customer Question:
{question}
"""

    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0
    )

    answer = response.choices[0].message.content.strip()

    if answer == "NOT_FOUND_IN_KNOWLEDGE_BASE":

        return {
            "status": "WEB_SEARCH_REQUIRED",
            "answer": None
        }

    return {
        "status": "SUCCESS",
        "answer": answer
    }