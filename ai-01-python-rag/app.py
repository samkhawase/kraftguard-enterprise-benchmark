"""RAG question answering over internal documents (ai-01-python-rag)."""
import os
import sys

import chromadb
from openai import OpenAI

client = OpenAI(api_key=os.environ["OPENAI_API_KEY"])
store = chromadb.PersistentClient(path="./.chroma")
collection = store.get_or_create_collection("handbook")


def retrieve(query: str, k: int = 4):
    hits = collection.query(query_texts=[query], n_results=k)
    return "\n---\n".join(hits["documents"][0]) if hits["documents"] else ""


def answer(question: str) -> str:
    context = retrieve(question)
    resp = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "Answer using only the supplied context."},
            {"role": "user", "content": f"Context:\n{context}\n\nQuestion: {question}"},
        ],
        temperature=0.2,
    )
    return resp.choices[0].message.content


if __name__ == "__main__":
    question = sys.argv[1] if len(sys.argv) > 1 else "What is the leave policy?"
    print(answer(question))
