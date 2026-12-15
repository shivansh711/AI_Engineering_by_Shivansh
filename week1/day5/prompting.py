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

def llm_ans(prompt):
    message = {
        "role":"user",
        "content":prompt
    }

    messages = [message]
    response = client.chat.completions.create(model = model, messages = messages)
    ans = response.choices[0].message.content
    return ans

good_prompt = """
# Role
You are a customer support assistant working for a mobile and laptop company.

# Task
Your job is to analyze customer complaints and classify each complaint
into the most appropriate category.

# Constraints
1. You must classify the complaint into exactly one category:
   - billing
   - technical
   - return
   - other

2. Use 'other' when the complaint is unrelated to mobile or laptop
   products or company services and give user reason and politely tell user you can not help in this complaint

3. Do not force unrelated complaints into billing, technical, or return.
4 help customer in solving teh issue

#Output
your answer should trimmed and concise

#Fallback
if the issue is unrelated to any of the categories mentioned in constraints, then the ans answer should be OTHER

# Customer Complaint
I want to replace the laptop
"""


print(llm_ans(good_prompt))