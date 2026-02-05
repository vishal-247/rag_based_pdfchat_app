from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Qdrant

import os
from google import genai
from dotenv import load_dotenv







# -------------------------------
# Split into chunks
# -------------------------------
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
)

chunks = text_splitter.split_documents(question)


# -------------------------------
# Create embeddings
# -------------------------------
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


vector_db= Qdrant.from_existing_collection(
    embedding=embeddings,
    collection_name="my_docs"
)



question =input("Enter your question: ")





result=vector_db.similarity_search_with_relevance_scores(question, k=5)
getcontext="\n\n\n".join([f"page content: {result.page_content}\n page number: {result.metadata['page_label']} \n file location: {result.metadata['source']}" for result in result])





system_prompt = '''
You are a helpful assistant that answers questions only based on the following context:\n\n

context:
{getcontext}
'''


# Load environment variables from a .env file (if present).
# Create a file named `.env` with a line like: GEMINI_API_KEY=your_api_key_here
load_dotenv()


# Read the key from the environment
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    raise SystemExit(
        "Missing GEMINI_API_KEY. Create a .env file or set the environment variable."
    )
# Initialize the client with the API key (pass as first arg or keyword depending on
# the library version). Using positional argument to match typical client constructors.
client = genai.Client(api_key=API_KEY)

response = client.models.generate_content(
    model="gemini-2.5-flash", contents=system_prompt
)
print(response.text)