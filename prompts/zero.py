# zero shot prompting: zero shot prompting is just telling the llm to do what you want like "hey do this, hay do that etc."
# (directly telling the llm what to do)
from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

client= OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url=os.getenv("BASE_URL")
)

response=client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[{"role":"system","content":"you are an expert in llm "},{"role":"user","content":"can you tell me how does aeroplanes fly"}]
)

print(response)