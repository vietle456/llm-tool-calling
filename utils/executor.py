from tools.calculator import calculator
from tools.search import web_search
from tools.weather import get_current_weather


def execute_tool(tool_name: str, args):
    if tool_name == "calculator":
        result = calculator(args["expression"])
        return f"{result}"
    elif tool_name == "web_search":
        result = web_search(args["query"])
        return f"{result}"
    elif tool_name == "get_current_weather":
        result = get_current_weather(args["city"])
        return f"{result}"
    else:
        raise ValueError(f"Unknown tool: {tool_name}")
