from tools.weather import WeatherTool
from tools.ls import LsTool
from tools.open_file import OpenFileTool
from tools.create_file import CreateFileTool
from tools.write_to_file import WriteToFileTool
class ToolService:
    def __init__(self):
        self.all_tools=[
            WeatherTool(),
            LsTool(),
            OpenFileTool(),
            CreateFileTool(),
            WriteToFileTool()
        ]
    def run_tools_if_called(self, response):
        tool_calls=response.get("message",{}).get("tool_calls",[])or []
        tool_response=""
        for tool_call in tool_calls:
            for tool in self.all_tools:
                if tool.get_name()==tool_call.get("function").get("name"):
                    tool_args=tool_call.get("function").get("arguments")
                    tool_response=tool.execute(tool_args)
                    return tool_response
        return ""
    def get_all_tools(self):
        formatted_tools = []
        for tool in self.all_tools:
            formatted_tools.append(tool.get_tool_description())
        return formatted_tools

    def is_tool_called_in_response(self, response):
        tool_calls=response.get("message",{}).get("tool_calls",[])or []
        return len(tool_calls)>0

    def get_tool_name(self, response):
        tool_calls=response.get("message",{}).get("tool_calls",[])or []
        return tool_calls[0].get("function").get("name")


        
    