import ollama
from tool_service import ToolService

class ChatWithContext:
    def __init__(self, model='gemma3:12b'):
        self.history = []
        self.model = model
        self.tool_service=ToolService()
    
    def send_message(self, input, autor="user"):
        self.history.append({'role': autor, 'content': input})
        
        response = ollama.chat(model=self.model, messages=self.history, tools=self.tool_service.get_all_tools())

        
        return response

    def save_response_interpretation(self, responseMessage):
        
        print("model:"+responseMessage)
        
        self.history.append({'role': 'assistant', 'content': responseMessage})
    


        