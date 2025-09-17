from llamaapi import LlamaAPI
from LlamaAPIRequests import *

def send_request_to_api(api_request: dict) -> dict:
    """Function responsible for the API request...
    
    Args:
        api_request (dict): dictionary (json) formatted API request - contains the structure of the prompt...
    """
    
    llama = LlamaAPI("LA-dc98a20bc3b6401cb2d13a4bf88a54491732a2c9ce1e4c179f0a5ec909fb14e5")

    print(f"This is the api request from inside the api pinger function: \n{api_request}")

    response = llama.run(api_request)
    
    if response.status_code == 200:
        try:
            response_data = response.json()  # Convert to JSON here
            print(f"This is the API response data: {response_data}")
            return response_data  # Return the parsed JSON data
        except ValueError:
            print("Error: Unable to parse response as JSON.")
            return {"error": "Invalid response format"}
    else:
        print(f"API request failed with status code: {response.status_code}")
        return {"error": "API request failed"}
        
