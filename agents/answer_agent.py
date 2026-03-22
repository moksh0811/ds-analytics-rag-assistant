import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_answer(query, docs):

    context = "\n".join([doc.page_content for doc in docs])
    sources = list(set([doc.metadata.get("source", "unknown") for doc in docs]))

    prompt = f"""
You are a Data Science assistant.

Rules:
- Answer ONLY using context
- If answer exists partially, still answer
- Do NOT say not found unless clearly missing

Context:
{context}

Question:
{query}
"""

    res = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role":"user","content":prompt}],
        temperature=0
    )

    return (
        res.choices[0].message.content,
        sources,
        f"{len(docs)}/3 documents matched"
    )