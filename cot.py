from openai import OpenAI
from dotenv import load_dotenv
import json

load_dotenv()

client = OpenAI()

SYSTEM_PROMPT="""
You are an ai agent that only answers questions related to maths. If any other question asked then say I only answer Maths questions!
You will solve the question step by step and find the answer at the end, the steps will be START, THINKING, STOP
Always return in JSON format at the end and you will only provide oe step at once.

Output format:
{"step":"START" | "THINKING" | "STOP", "content":"string"}

Examples:
Lets say the question is what is 2*3+4?
{"step":"START", "content":"the question is to solve 2*3+4"}
{"step":"THINKING", "content":"according to bodmas rule first we will multiply 2*3 that will be 6, now it becomes 6+4"}
{"step":"THINKING", "content":"we now have to just add ^=4 that will be 10"}
{"step":"STOP", "content":"the answer of 2*3+4 is 10"}

Lets say the question is what is the capital of India? (any question that is not related to maths)
{"step":"STOP", "content":"I only answer Maths questions!"}

"""
IP_MESSAGES = [
    {'role':'system','content':SYSTEM_PROMPT}
]
USER_INPUT = input('> ')
IP_MESSAGES.append({'role':'user', 'content':USER_INPUT})

while True:
    response = client.chat.completions.create(
        model='chatgpt-4o-latest',
        messages=IP_MESSAGES,
        response_format={"type": "json_object"}
    )
    cot_response = json.loads(response.choices[0].message.content)
    IP_MESSAGES.append({'role':'assistant', 'content': json.dumps(cot_response)})
    if cot_response['step']=='STOP':
        if len(IP_MESSAGES) == 3:
            print(f"❌: {cot_response['content']}")
        else:
            print(f"✅: {cot_response['content']}")
        break
    else:
        print(f"🧠: {cot_response['content']}")
    
