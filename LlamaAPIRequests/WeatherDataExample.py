def get_api_request() -> dict:
    return {
        "model": "llama3.2-11b-vision",
        "messages": [
            {"role": "user", "content": "What is the weather like in Boston?"}
        ],
        "functions": [
            {
                "name": "get_current_weather",
                "description": "Get the current weather in a given location",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "location": {
                            "type": "string",
                            "description": "The city and state, e.g. San Francisco, CA"
                        },
                        "days": {
                            "type": "number",
                            "description": "for how many days ahead you wants the forecast"
                        },
                        "unit": {"type": "string", "enum": ["celsius", "fahrenheit"]}
                    }
                },
                "required": ["location", "days"]
            }
        ],
        "stream": False,
        "function_call": "get_current_weather",
        "max_token": 10,
        "temperature": 0.2
    }