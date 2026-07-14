CALCULATOR_TOOL_SCHEMA = {
    "type": "function",
    "function": {
        "name": "calculator",
        "description": "Calculate the given expression by user and return the calculate result.",
        "parameters": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "The expression to calculate.",
                }
            },
            "required": ["expression"],
        },
    },
}

SEARCH_TOOL_SCHEMA = {
    "type": "function",
    "function": {
        "name": "web_search",
        "description": "search the web using the user query.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {
                    "type": "string",
                    "description": "Search query.",
                }
            },
            "required": ["query"],
        },
    },
}

WEATHER_TOOL_SCHEMA = {
    "type": "function",
    "function": {
        "name": "get_current_weather",
        "description": (
            "Get the current weather conditions for a given city. "
            "Returns temperature, feels-like temperature, humidity, wind speed, "
            "wind direction, precipitation, and a plain-English weather condition."
        ),
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "The name of the city to get weather for, e.g. 'Hanoi', 'Tokyo', 'New York'.",
                }
            },
            "required": ["city"],
        },
    },
}

TOOL_SCHEMAS = [CALCULATOR_TOOL_SCHEMA, SEARCH_TOOL_SCHEMA, WEATHER_TOOL_SCHEMA]
