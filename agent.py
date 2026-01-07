from openai import OpenAI
from dotenv import load_dotenv
import requests
from pydantic import BaseModel
from typing import Optional

load_dotenv()

client = OpenAI()

class AgentResponse(BaseModel):
    step: str
    content: str
    tool: Optional[str] = None

def fetch_weather(city: str) -> str:
    url = f'https://wttr.in/{city.lower()}?format=%C+%t'
    res = requests.get(url)
    if res.status_code == 200:
        return f'Weather in {city} is {res.text}'
    return 'Something went wrong'

SYSTEM_PROMPT = """
You are an AI agent that provides weather of a City using Tools that fetch weather. You will only respond to weather queries of city and nothing else.
You will use Chain of thought process to fetch data.

Rules:
- Only return the data in valid JSON format
- The return output will be like {"step":"START" | "END" | "PROCESS" | "TOOL" | "TOOL_OUTPUT", "content":"string", "tool":"fetch_weather"}

Example 1:
Lets say the query is What is the temperature in Delhi?
{"step":"START", "content":"The user wants to find the temperature of Delhi"}
{"step":"PROCESS", "content":"I found that Delhi is in the country India"}
{"step":"PROCESS", "content":"Let me hand the process over to the tool fetch_weather"}
{"step":"TOOL", "content":"Delhi", "tool":"fetch_weather"}
{"step":"TOOL_OUTPUT", "content":"Weather in Delhi is Haze +14°C"}
{"step":"PROCESS", "content":"The tool says that the weather in Delhi is Haze +14°C"}
{"step":"END", "content":"Delhi is in India and weather in Delhi is Haze +14°C"}

Example 2:
Lets say the query is What is the capital of Delhi?
{"step":"END", "content":"I only give output related to weather"}
"""

IP_MESSAGES = [
    {'role': 'system', 'content': SYSTEM_PROMPT}
]

USER_INPUT = input('> ')
IP_MESSAGES.append({'role': 'user', 'content': USER_INPUT})

while True:
    response = client.beta.chat.completions.parse(
        model='gpt-4o-2024-08-06', 
        messages=IP_MESSAGES,
        response_format=AgentResponse  
    )
    
    cot_response = response.choices[0].message.parsed
    
    if cot_response.step == 'START':
        print(f"🔥: {cot_response.content}")
        IP_MESSAGES.append({'role': 'assistant', 'content': cot_response.model_dump_json()})
        
    elif cot_response.step == 'PROCESS':
        print(f"🔥: {cot_response.content}")
        IP_MESSAGES.append({'role': 'assistant', 'content': cot_response.model_dump_json()})
        
    elif cot_response.step == 'TOOL':
        print(f"🔨 Calling tool: {cot_response.tool} with input: {cot_response.content}")
        IP_MESSAGES.append({'role': 'assistant', 'content': cot_response.model_dump_json()})
        
        if cot_response.tool == 'fetch_weather':
            tool_result = fetch_weather(cot_response.content)
            print(f"🔧 Tool result: {tool_result}")
            IP_MESSAGES.append({'role': 'user', 'content': f'{{"step": "TOOL_OUTPUT", "content": "{tool_result}"}}'})
        else:
            print(f"❌ Unknown tool: {cot_response.tool}")
            
    elif cot_response.step == 'END':
        print(f"🤖: {cot_response.content}")
        IP_MESSAGES.append({'role': 'assistant', 'content': cot_response.model_dump_json()})
        break