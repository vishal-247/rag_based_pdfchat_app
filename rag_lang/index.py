from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from qdrant_client import QdrantClient
from langchain_community.vectorstores import Qdrant


# -------------------------------
# Load PDF
# -------------------------------
pdf_path = Path(__file__).parent / "cp-book.pdf"

loader = PyPDFLoader(str(pdf_path))
docs = loader.load()


# -------------------------------
# Split into chunks
# -------------------------------
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
)

chunks = text_splitter.split_documents(docs)


# -------------------------------
# Create embeddings
# -------------------------------
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# -------------------------------
# Store in Qdrant
# -------------------------------
client = QdrantClient(
    host="localhost",
    port=6333
)

vectorstore = Qdrant.from_documents(
    documents=chunks,
    embedding=embeddings,
    force_recreate=True,
    collection_name="my_docs"
)

print("✅ Documents embedded & stored in Qdrant")
