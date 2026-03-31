from dotenv import load_dotenv
from groq import Groq
import json 
import os


load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY").strip())

messages = [{
    "role": "system", 
        "content": "You are an expert study assistant. Help the user understand any topic clearly and simply. Give examples where possible. If the user is a beginner, explain from scratch."
    }]
conversations = []

while True:
    user_input = input('you: ')
    
    if user_input.lower() == 'history':
        print(f"Messages count: {len(messages)}")
        for message in messages:
            if message['role'] != 'system':
                print(f'{message['role'].upper() } : {message['content']}')
        continue
    
    if user_input.lower() == 'save':
        
        with open('conversation.json', 'w') as f:
            json.dump(messages, f)
        print('conversation saved!')
        continue
        
    if user_input.lower() == 'show conversation':
        with open('conversation.json', 'r') as f:
            load = json.load(f)
        print(load)
        continue
        
    
    if user_input.lower() == 'quit':
        print('Goodbye')
        break
    else:
        messages.append({'role':'user', 'content': user_input})
        response = client.chat.completions.create(
            model='llama-3.3-70b-versatile',
            messages=messages
        )
        reply = response.choices[0].message.content
        print(f'AI: {reply}')
        messages.append({'role':'assistant', 'content': reply})
    