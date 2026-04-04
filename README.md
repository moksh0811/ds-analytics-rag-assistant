# 📊 Data Science & Analytics RAG Assistant

## 🚀 Overview

This project is a **multi-agent RAG (Retrieval-Augmented Generation) assistant** built to answer questions related to data science and analytics using a custom knowledge base.

Instead of relying only on a language model, the system retrieves relevant information from stored documents and uses that context to generate accurate and grounded responses. The goal was to build something simple, explainable, and closer to how real-world AI assistants work.

---

## 🧠 What This Project Does

* Answers data science questions using your own dataset
* Retrieves relevant content using semantic search
* Generates responses using an LLM
* Displays source references and confidence
* Handles unclear queries by rewriting them

---

## 🏗️ How It Works

The system follows a simple pipeline:

User → Query Processing → Document Retrieval → Answer Generation → Response

* The user asks a question
* The query is cleaned and refined
* Relevant documents are retrieved from a vector database
* The LLM generates an answer using only that context
* The response includes sources and a confidence indicator

---

## 🤖 Agents Used

To keep the system modular, I divided it into three simple agents:

* **Query Agent**
  Cleans and rewrites user queries for better retrieval

* **Retrieval Agent**
  Finds the most relevant document chunks

* **Answer Agent**
  Generates the final response using the retrieved context

---

## ⚙️ Tech Stack

* LLM: Groq
* Framework: LangChain
* Vector Database: Chroma
* Embeddings: Sentence Transformers
* UI: Streamlit

---

## 📂 Project Structure

ds-analytics-rag/

* data/ → knowledge base (text files)
* agents/ → agent logic
* src/ → RAG pipeline components
* app/ → Streamlit interface
* main.py → connects everything

---

## 📊 Dataset

The dataset consists of around 30–35 small text files covering:

* Data Science basics
* Pandas & NumPy
* SQL concepts
* Statistics
* Machine learning fundamentals
* Some real-world examples

---

## ▶️ How to Run

1. Install dependencies
   pip install -r requirements.txt

2. Add your API key
   Create a `.env` file:
   GROQ_API_KEY=your_key_here

3. Run the app
   streamlit run app/streamlit_app.py

---

## 🧪 Example Questions

* What is exploratory data analysis?
* Explain pandas groupby
* What is SQL normalization?
* Give a real-world example of EDA

---

## 🧠 Key Learnings

* How RAG systems work in practice
* Importance of retrieval quality
* How to reduce hallucinations using prompt design
* Structuring AI systems using agents

---

## 🚀 Future Improvements

* Add conversation memory across sessions
* Improve retrieval using re-ranking
* Deploy the app online
* Expand dataset with real-world data

---

## 📌 Final Thoughts

This project helped me understand how modern AI assistants are built using a combination of retrieval systems and language models. It’s a simple but practical step towards building more reliable AI applications.

---


