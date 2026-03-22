import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def rewrite_query(query):
    prompt = f"""
Rewrite the query clearly but DO NOT change its meaning.

Query:
{query}

Rewritten:
"""
    res = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role":"user","content":prompt}],
        temperature=0
    )
    return res.choices[0].message.content.strip()