import os
from langchain_chroma import Chroma   # ✅ NEW PACKAGE
from langchain_community.embeddings import HuggingFaceEmbeddings

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "..", "vectordb")

embedding = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = Chroma(persist_directory=DB_PATH, embedding_function=embedding)


def retrieve_docs(query, user_role):
    user_role = user_role.lower()

    print("\n🔐 Role:", user_role)

    # 👑 CEO → full access
    if user_role == "ceo":
        return db.similarity_search(query, k=5)

    # 🔒 Filtered retrieval
    results = db.similarity_search(
        query,
        k=5,
        filter={"department": user_role}
    )

    print(f"📊 Retrieved {len(results)} docs")

    # 🔁 Fallback (important)
    if not results:
        print("⚠️ Fallback triggered")
        all_docs = db.similarity_search(query, k=10)

        results = [
            d for d in all_docs
            if d.metadata.get("department", "").lower() == user_role
        ]

        print(f"📊 After fallback: {len(results)}")

    return results