import ollama
from agent import Agent

agent=Agent(model='qwen8bContext')

while True:
    user_input = input("You: ")
    if user_input.lower() == '/exit':
        break
    response = agent.chat_with_context(user_input)
    
    