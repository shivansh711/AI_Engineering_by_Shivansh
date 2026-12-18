import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from time import sleep

load_dotenv()

my_api_Key = os.getenv("GROQ_API_KEY")

if not my_api_Key:
    raise ValueError("API not found")

client = Groq(api_key=my_api_Key)

model = "openai/gpt-oss-120b"

# global variable 
JD="""
We are hiring a Backend Python Developer.

Requirements:
- Strong Python
- FastAPI or Django
- PostgreSQL
- Docker
- AWS
- REST APIs
- 2+ years of experience
"""

#Part 1
# global variable 

RESUME="""
Name: Rahul Sharma

Experience:
3 years as a Software Developer.

Skills:
Python, FastAPI, MySQL, Docker,
REST APIs, Git

Projects:
Built a food delivery backend using
FastAPI and MySQL.

Deployed applications using Docker.
"""

#Part 2:
# LLM call fucntions

def ask_llm(system_prompt,user_prompt):
    system_message = {
        "role":"system",
        "content":system_prompt
    }
    user_message = {
        "role":"user",
        "content":user_prompt
    }

    messages = [system_message,user_message]
    response = client.chat.completions.create(model = model,messages = messages)
    answer = response.choices[0].message.content
    return answer

# part 3:
# resume extraction functions
def resume_extraction(RESUME):
    print("skills from resume:")
    system_prompt="""
    You are a professional HR assistant. Extract the skills from the candidates resume provided.
    Only return the skills no other information. Do not invent any skillsby yourself.
    Output Format:
    Skills should be separated by commas. Just return comma separated skills do not return any other filler information
    """
    user_prompt=f"""
    Extract the skills from this resume
    {RESUME}
    """
    return ask_llm(system_prompt,user_prompt)

#Part 4:
# jd resume extraction function
def jd_extraction(JD):
    print("skills from JD:")
    system_prompt="""
    You are a professional HR assistant. Extract the skills from the Job description  provided.
    Only return the skills no other information. Do not invent any skills by yourself.
    Output Format:
    Skills should be separated by commas. Just return comma separated skills do not return any other filler information
    """
    user_prompt=f"""
    Extract the skills from this JD
    {JD}
    """
    return ask_llm(system_prompt,user_prompt)

#Part 5:
# jd skills and resume skills match functions 
def match_skills(candidate,jd):
    print("Matching skills :")
    system_prompt="""
    You are a professional HR assistant. compare the skills of candidate and the skills required in the JD and produce a final score between
    1 and 100. also produce a short verdict whther the candidate is a good fit for the role.
    """
    user_prompt=f"""
    Compare and matc h the skills
    JD:
    {jd}
    Candidate:
    {candidate}
    """

    return ask_llm(system_prompt, user_prompt)

candidate = resume_extraction(RESUME)
print(candidate)
sleep(2)
jd = jd_extraction(JD)
print(jd)
sleep(2)
score = match_skills(candidate,jd)
print(score)

