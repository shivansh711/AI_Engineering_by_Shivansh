import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")
if not my_api_key:
    raise ValueError("api error")

client = Groq(api_key = my_api_key)

model = "openai/gpt-oss-120b"



#structure it with the help of pydantic
from pydantic import BaseModel
class Ticket(BaseModel):
    name:str
    email:str
    issue:str

schema= Ticket.model_json_schema()
response_format={
    "type":"json_object"
}

system_prompt=f""" Extract the personal information from the ticket strictly based on this schema.{schema} and give me json output."""
message_system={
    "role":"system",
    "content":system_prompt
}



text= "Hello my name is Shivansh. I have an iphone which is not working at all. My address is delhi. My email is abc@gmail.com. My contact number is 8723897432"
role="user"
# now i will tell my lmm that this is ticket ans you have to exctract the information from this 
prompt =f'''this is a customer ticket. Extract the personal information from this {text}''' 

message ={
    "role":role,
    "content":prompt
}

messages =[message_system,message]
response = client.chat.completions.create(model = model, messages = messages, response_format = response_format)



answer = response.choices[0].message.content
print(answer)

#how to read it 
import json
raw_json=answer
data_file= json.loads(raw_json)
ticket=Ticket(**data_file)

print(ticket.name)
print(ticket.email)
print(ticket.issue)