import os
from google import genai
from dotenv import load_dotenv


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
    model="gemini-2.5-flash", contents="hello how are you!"
)
print(response.text)
