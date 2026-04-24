import os
from langchain_community.document_loaders import PyPDFLoader, TextLoader, CSVLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings

# Paths (IMPORTANT: adjust if needed)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "..", "data")
DB_PATH = os.path.join(BASE_DIR, "..", "vectordb")


def load_documents():
    documents = []

    print("📂 Reading data from:", DATA_PATH)

    for department in os.listdir(DATA_PATH):
        dept_path = os.path.join(DATA_PATH, department)

        if not os.path.isdir(dept_path):
            continue

        for file in os.listdir(dept_path):
            file_path = os.path.join(dept_path, file)

            try:
                if file.endswith(".pdf"):
                    loader = PyPDFLoader(file_path)
                elif file.endswith(".txt"):
                    loader = TextLoader(file_path, encoding="utf-8")
                elif file.endswith(".csv"):
                    loader = CSVLoader(file_path)
                else:
                    continue

                docs = loader.load()

                # Add metadata for RBAC
                for doc in docs:
                    doc.metadata["department"] = department

                documents.extend(docs)

                print(f"✅ Loaded: {file_path}")

            except Exception as e:
                print(f"❌ Error loading {file_path}: {e}")

    return documents


def split_documents(documents):
    print("✂️ Splitting documents...")

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = splitter.split_documents(documents)

    print(f"✅ Total chunks created: {len(chunks)}")
    return chunks


def create_vector_db(chunks):
    print("🧠 Creating embeddings...")

    embedding = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    print("💾 Storing in vector database...")

    vectordb = Chroma.from_documents(
        documents=chunks,
        embedding=embedding,
        persist_directory=DB_PATH
    )

    vectordb.persist()
    print("✅ Vector DB created successfully at:", DB_PATH)


if __name__ == "__main__":
    print("🚀 Starting ingestion pipeline...\n")

    docs = load_documents()
    print(f"\n📊 Total documents loaded: {len(docs)}")

    if len(docs) == 0:
        print("⚠️ No documents found! Check your data folder.")
        exit()

    chunks = split_documents(docs)
    create_vector_db(chunks)

    print("\n🎉 Ingestion completed successfully!")