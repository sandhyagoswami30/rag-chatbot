import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate

from retrieval.retriever import retrieve_docs
from guardrails.guardrails import apply_guardrails

load_dotenv()

# ✅ LLM
llm = ChatGroq(
    model_name="llama-3.1-8b-instant",
    temperature=0
)

# ✅ Prompt
prompt = ChatPromptTemplate.from_template("""
You are an internal company assistant.

STRICT RULES:
- Answer ONLY from the given context
- Do NOT guess
- If not found, say: "I could not find this information in company data."

Context:
{context}

Question:
{question}
""")

# ✅ CREATE CHAIN (YOU MISSED THIS)
chain = prompt | llm


def generate_answer(query, role):

    # 🔐 STEP 1: Guardrails BEFORE retrieval
    guardrail_response = apply_guardrails(query, "", role)
    if guardrail_response:
        return guardrail_response

    # 🔍 STEP 2: Retrieve docs
    docs = retrieve_docs(query, role)

    if not docs:
        return "❌ Access denied or no relevant data found."

    context = "\n\n".join([doc.page_content for doc in docs])

    # 🔐 STEP 3: Guardrails AFTER retrieval
    guardrail_response = apply_guardrails(query, context, role)
    if guardrail_response:
        return guardrail_response

    # 🤖 STEP 4: LLM
    response = chain.invoke({
        "context": context,
        "question": query
    })

    return response.content


# ▶️ Run chatbot
if __name__ == "__main__":
    role = input("Enter role (HR / Finance / Marketing / CEO): ")
    query = input("Ask your question: ")

    answer = generate_answer(query, role)

    print("\n🤖 Answer:\n")
    print(answer)