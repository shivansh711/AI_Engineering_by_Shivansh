import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_Key = os.getenv("GROQ_API_KEY")

if not my_api_Key:
    raise ValueError("API not found")

client = Groq(api_key=my_api_Key)

model = "openai/gpt-oss-120b"

role="user"
prompt = "suggest a name for my food company"

#system 
message_system={
    "role":"system",
    "content":"You are a brand manager who suggest name for my food company. name should be in one word"    
}

#message me role and content
message = {
    "role":role,
    "content":prompt
}

messages = [message_system,message]

#Temperature by default is 0 meaning safe
response = client.chat.completions.create(model = model, messages = messages, temperature=0)
answer = response.choices[0].message.content
print(answer)