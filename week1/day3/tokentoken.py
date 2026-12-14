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
prompt1 = "Hi!"
prompt2 = "Explain time travel in details"
prompt3 = "write a 1000 word essay on machine learning"

prompts = [prompt1,prompt2,prompt3]
for prompt in prompts:
    message = {
    "role":role,
    "content":prompt
}
    messages = [message]
    response = client.chat.completions.create(model = model, messages = messages, max_tokens=50)
    usage=response.usage
    print(f"Prompt: {prompt} -->your tokens: {usage.prompt_tokens} completion_tokens: {usage.completion_tokens} total tokens: {usage.total_tokens} Finish Reason: {response.choices[0].finish_reason}")
