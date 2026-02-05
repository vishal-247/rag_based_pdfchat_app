from openai import openAI
from dotenv import load_dotenv
import os


load_dotenv()

client= openAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url=os.getenv("BASE_URL")
)
  