import LLMResponseExtraction.Extractor
import LLMResponseProcessing.Processor
import MainScripts.MainLlama
import RawOutputData
import json
import os

# Getting the raw data file...
raw_directory_name = "RawOutputData"
raw_filename = "DetailedHVCTEMParser2.json"
raw_filepath = os.path.join(raw_directory_name, raw_filename)

# Read in the raw data file...
with open(raw_filepath, "r") as file:
    response = json.load(file)

# Extract the response from the raw data file as a json file. Save the json file...
extracted_directory_name = "ExtractedOutputData"
extracted_filename = "DetailedHVCTEMResults.json"
extracted_filepath = os.path.join(extracted_directory_name, extracted_filename)

partially_extracted_response = LLMResponseExtraction.Extractor.llama_response_extractor(response)
extracted_response_json = LLMResponseExtraction.Extractor.extract_json_response(partially_extracted_response)
LLMResponseExtraction.Extractor.save_extracted_json_response(extracted_response_json, extracted_filepath)

# Use the extracted response as a string for further processing...
extracted_response = json.dumps(extracted_response_json)

processed_directory_name = "ProcessedOutputData"
processed_filename = "ProcessedDetailedHVCTEMResults.json"
processed_filepath = os.path.join(processed_directory_name, processed_filename)

print(f"This is the string we are using to create the second API request... \n{extracted_response}")

response_conversion_request = LLMResponseProcessing.Processor.get_conversion_request(extracted_response)

print(f"This is the final API request: \n{response_conversion_request}")

# Query the LLM API *again* to convert the response into one or more rigourous data structures...
# TODO - Will have to code this cleaner, but this is just a first iteration to see if it works...
converted_data = MainScripts.MainLlama.send_request_to_api(response_conversion_request)
print(converted_data)

# Save the converted data to a FinalData directory in json format...
final_directory_name = "FinalData"
final_filename = "FinalDetailedHVCTEMResults.json"
final_filepath = os.path.join(final_directory_name, final_filename)

with open(final_filepath, "w", encoding="utf-8") as file:
    json.dump(converted_data, file, indent=4)

