import json

def llama_response_extractor(response: dict) -> str:
    
    # Access the correct part of the response...
    response_text = response["choices"][0]["message"]["content"]
    
    return response_text

def extract_json_response(text: str) -> dict:
    start = text.find('{')
    end = text.rfind('}') + 1
    if start != -1 and end != 0:
        json_str = text[start:end]
        return json.loads(json_str)
    return None

def save_extracted_json_response(response: dict, output_filepath: str) -> None:
    with open(output_filepath, "w", encoding="utf-8") as file:
        json.dump(response, file, indent=4)
