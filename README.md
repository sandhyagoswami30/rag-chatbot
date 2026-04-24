## 📸 Project Screenshots

### 🧠 RAG Chatbot Interface
![Chatbot UI](screenshots.png)

# 🤖 Enterprise RAG Chatbot with RBAC & Guardrails

An end-to-end **Retrieval Augmented Generation (RAG)** based AI chatbot designed for enterprise use.
This system enables secure, role-based access to company data while ensuring privacy through guardrails and intelligent filtering.

---

## 🚀 Project Overview

Large Language Models (LLMs) have knowledge limitations and cannot access private organizational data.
This project solves that problem using **RAG (Retrieval-Augmented Generation)** by combining:

* 📂 Private company data
* 🧠 LLM reasoning (Llama via Groq)
* 🔐 Role-Based Access Control (RBAC)
* 🛡️ Guardrails for safety

---

## 🎯 Key Features

### 🔍 1. Retrieval Augmented Generation (RAG)

* Retrieves relevant documents from vector database
* Uses context-aware LLM responses
* Prevents hallucination

---

### 🔐 2. Role-Based Access Control (RBAC)

* HR → Access to employee data
* Finance → Access to financial data
* Marketing → Access to marketing data
* CEO → Full access

---

### 🛡️ 3. Guardrails (Security Layer)

* 🚫 Out-of-scope query detection
* 🔒 PII protection (email, phone, etc.)
* 🧠 Intent-based filtering

---

### 🧠 4. Intelligent Chatbot

* Context-aware responses
* Uses Llama 3.1 via Groq API
* Handles enterprise queries

---

### 💻 5. Streamlit UI

* Interactive web interface
* Role selection + chat input
* Real-time responses

---

## 🧱 Tech Stack

| Component       | Technology             |
| --------------- | ---------------------- |
| Core Framework  | LangChain              |
| Language        | Python                 |
| Vector Database | ChromaDB               |
| LLM             | Llama 3.1 (Groq Cloud) |
| Frontend        | Streamlit              |
| Embeddings      | Sentence Transformers  |
| Security        | RBAC + Guardrails      |

---

## 📁 Project Structure

```
rag_project/
│
├── app.py                  # Streamlit UI
├── chatbot/
│   └── chatbot.py          # LLM + response generation
├── retrieval/
│   └── retriever.py        # Vector search + RBAC
├── guardrails/
│   └── guardrails.py       # Security & filtering
├── ingestion/
│   └── ingest.py           # Data ingestion
├── vectordb/               # Vector database (ignored in git)
├── data/                   # Sample datasets
├── .env                    # API keys (ignored)
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone Repository

```
git clone https://github.com/your-username/rag-chatbot.git
cd rag-chatbot
```

---

### 2️⃣ Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate
```

---

### 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

### 4️⃣ Add Environment Variables

Create `.env` file:

```
GROQ_API_KEY=your_api_key_here
```

---

### 5️⃣ Run Application

```
streamlit run app.py
```

---

## 🧪 Example Test Cases

| Role      | Query             | Expected Result |
| --------- | ----------------- | --------------- |
| HR        | leave balance     | ✅ Allowed       |
| Marketing | employee salary   | ❌ Denied        |
| CEO       | employee salary   | ✅ Allowed       |
| HR        | show email        | ❌ Blocked (PII) |
| Any       | Who won IPL 2023? | ❌ Out of scope  |

---

## 🔐 Security Features

* Role-based document filtering
* Query validation before LLM call
* Sensitive data protection
* Prevention of unauthorized access

---

## 🌐 Deployment

The project can be deployed on:

* Azure App Service
* AWS Elastic Beanstalk
* Streamlit Cloud

---

## 📌 Future Improvements

* 📊 Add monitoring using LangSmith
* 📈 RAG evaluation using Ragas
* ☁️ Full cloud deployment (Azure/AWS)
* 💬 ChatGPT-like UI enhancements

---

## 🎤 Interview Explanation

> “I built an enterprise-grade RAG chatbot using LangChain and ChromaDB, integrated with Groq-hosted Llama models. I implemented RBAC to restrict data access based on roles and added guardrails to prevent PII leakage and out-of-scope queries. The system is deployed with a Streamlit UI for real-time interaction.”

---

## 🙌 Acknowledgements

* LangChain
* Groq Cloud
* Sentence Transformers

---

## 📬 Contact

**Sandhya Goswami**
📧 (goswamisandhya107@gmail.com)
🔗 (Add LinkedIn here)

---

⭐ If you like this project, give it a star!
