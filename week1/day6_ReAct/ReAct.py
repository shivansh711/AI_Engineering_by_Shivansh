import os
import re
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
import time

load_dotenv()
my_api_Key = os.getenv("GROQ_API_KEY")

if not my_api_Key:
    raise ValueError("API not found")

client = Groq(api_key=my_api_Key)

model = "openai/gpt-oss-120b"

def get_product_price(product):
    if product == 'iPhone 17':
        return 1000
    elif product == 'iPhone 15':
        return 500
    else:
        return 0


def calculator(expression):
    try:
        return eval(expression)
    except:
        return 'calc error'


tools = {
    "get_product_price" : get_product_price,
    "calculator": calculator 
}

system_prompt = """
You are a shopping assistant.

You have these tools:

get_product_price(product)
calculator(expression)
IMPORTANT:
Call tools exactly like these examples:

Action: get_product_price("iPhone 17")
Action: calculator("5000 - 1000")

Never write:
get_product_price(product="iPhone 17")

Never write:
calculator(expression="5000 - 1000")
Follow these rules:

1. Decide what you need to do next.
2. Call ONLY ONE tool at a time.
3. After writing an Action, STOP immediately.
4. Never guess or invent a tool result.
5. Wait until you receive an Observation.
6. Then decide your next action.
7. When the task is complete, give the Final Answer.

Format:

Thought: Briefly explain your reasoning.
Action: tool_name(argument)

When finished:

Final Answer: your answer
"""
def run_agent(prompt):
    messages = [
        {
            "role":"system",
            "content":system_prompt
        },
        {
            "role":"user",
            "content":prompt
        }
    ]

    for step in range(20):
        print("\n------------------")
        print("STEP", step + 1)
        print("------------------")

        response = client.chat.completions.create(
            model = model,
            messages = messages,
            temperature = 0 
        )

        answer = response.choices[0].message.content
        print(answer)

        # task completed
        if "Final Answer" in answer:
            break

        #find the actions
        match = re.search(
            r"Action:\s*(\w+)\((.*?)\)",
            answer
        )

        # if there is a match then we will take the tool name and tool input
        if match:
            tool_name = match.group(1)
            tool_input = match.group(2)
            tool_input = tool_input.strip()
            tool_input = tool_input.strip('"')

        # search the tool in the tool store

        if tool_name in tools:
            tool = tools[tool_name]
            observation = tool(tool_input)
        else:
            observation = "Tool not found"

        print(
                "Observation:",
                observation
            )

        # now we will add the observation in the llm memory because it is not necessary that this observation is the final answer
        # with this observation we can derive the final answer

        messages.append({
                "role": "assistant",
                "content": answer
        })

        # Give tool result back to LLM
        messages.append({
                "role": "user",
                "content":
                    "Observation: "
                    + str(observation)
        })
        time.sleep(5)


prompt = """I have 5000 rupees. What is the price of an iphone 17?
and how much money will I have left?"""

run_agent(prompt)