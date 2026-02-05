from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client=OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url=os.getenv("BASE_URL")
)

response=client.chat.completions.create(
    temperature=0.5,
    model="gemini-2.5-flash",
    messages=[{"role":"system","content":"act as an assistant and give very short answers to the questions."},{"role":"user","content":"tell me a joke!"}]
)
print(response.choices[0].message.content)