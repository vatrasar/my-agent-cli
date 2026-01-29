import ollama
from chat import ChatWithContext
from tool_service import ToolService
class Agent:
    def __init__(self, model='gemma3:12b'):
        self.agentContext=ChatWithContext(model)
        self.tool_service=ToolService()
    
    def chat_with_context(self, user_input):
        response=self.agentContext.send_message(user_input) 
        while self.tool_service.is_tool_called_in_response(response=response):
            tool_name=self.tool_service.get_tool_name(response)
            response_interpretation="call tool with name "+tool_name
            self.agentContext.save_response_interpretation(response_interpretation)
            tool_response=self.tool_service.run_tools_if_called(response)
            response=self.agentContext.send_message(tool_response, autor="Tool") 

        
        response_interpretation=response.get("message",{}).get("content","")
        self.agentContext.save_response_interpretation(response_interpretation)

    def intepret_response(self, response):
        tool_response=self.tool_service.run_tools_if_called(response)
    