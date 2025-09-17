import os
import json
import importlib
from typing import NamedTuple
from types import ModuleType

class LLMModules(NamedTuple):
    """This is just used to specify the data structure of the LLM <> Request pair..."""
    llm_main_script: ModuleType
    api_request_generator: ModuleType

# Load configuration
def load_config(config_path: str = 'Config/Config.json') -> dict:
    try:
        with open(config_path, 'r') as config_file:
            return json.load(config_file)
    except FileNotFoundError as e:
        print(f"Config file not found properly... Check location/name. {e}")

# Get the relevant LLM modules...
def get_LLMModules(llm_name: str, api_request_generator_name: str) -> LLMModules:
    """Get a tuple with the name of the LLM chosen, along with the name of the specific API request module..."""
    if llm_name.lower().strip() == "llama":
        llm_script_module = importlib.import_module(f"MainScripts.MainLlama")
        api_request_module = importlib.import_module(f"LlamaAPIRequests.{api_request_generator_name}") # This module is the class for the script for the specific API ping
    elif llm_name.lower().strip() == "openai":
        llm_script_module = importlib.import_module(f"MainScripts.MainOpenAI")
        api_request_module = importlib.import_module(f"OpenAIAPIRequests.{api_request_generator_name}")
    else:
        raise ValueError(f"Unsupported LLM: {llm_name}, or the API request generator {api_request_generator_name} is not found...")
    return LLMModules(llm_main_script=llm_script_module, api_request_generator=api_request_module)

def main():
    # Load the user inputs file...
    config = load_config()
    
    # Get relevant information from config...
    llm_name = config["llm_name"]
    api_request_generator_name = config["api_request_generator_name"]
    
    # Get a correct instance of LLMModules...
    llm_main_script, api_request_generator_script = get_LLMModules(llm_name, api_request_generator_name)

    # Get the function from the api_request_generator_module...
    api_request_generator = getattr(api_request_generator_script, "get_api_request")
    api_requester = getattr(llm_main_script, "send_request_to_api")

    # Handle text input if specified in config...
    text = None
    if config.get("text_file"): # If the user has specified a text file...
        text_path = os.path.join("InputData", config["text_file"])
        with open(text_path, "r", encoding="utf-8") as file:
            text = file.read()    
    
    # Run the API request function, possibly with text if provided...
    if text:
        request_json = api_request_generator(text)
        response = api_requester(request_json)
    else:
        request_json = api_request_generator()
        response = api_requester(request_json)
    
    # Process response with the selected LLM...
    processed_output = response.json()
    
    # Save the processed output to RawOutputData
    output_path = os.path.join("RawOutputData", config["output_filename"])
    with open(output_path, "w", encoding="utf-8") as output_file:
        json.dump(processed_output, output_file, indent=4)
    
    print(f"Processed output saved to {output_path}")

if __name__ == "__main__":
    main()