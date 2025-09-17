def get_api_request(paper) -> dict:
    return {
        "model": "llama3.2-11b-vision",
        "messages": [
            {
                "role": "user",
                "content": (
                    f"Extract key information from this scientific paper on techno-economic assessment. "
                    f"Focus on providing a structured response with the following details:\n\n"
                    f"1. **High-value compound name**: What is the main compound being extracted?\n"
                    f"2. **Unit operations**: Describe the downstream unit operations in the process.\n"
                    f"3. **Process size**: Provide the scale of the process, ideally in tonnes/year of biomass.\n"
                    f"4. **Cost breakdown**: Give a detailed breakdown of costs for each unit operation.\n\n"
                    f"Here is the paper text:\n\n{paper}"
                ),
            }
        ],
        "functions": [
            {
                "name": "get_paper_summary",
                "description": "Extracts key information from a techno-economic assessment, including the compound name, unit operations, process size, and cost breakdown.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "target_compound": {
                            "type": "string",
                            "description": "Name of the high-value compound extracted in the process.",
                        },
                        "unit_operations": {
                            "type": "string",
                            "description": "Description of the downstream unit operations used in the process.",
                        },
                        "process_size": {
                            "type": "string",
                            "description": "The size of the process in terms of annual biomass production (e.g., tonnes/year).",
                        },
                        "cost_breakdown": {
                            "type": "string",
                            "description": "Detailed breakdown of costs associated with each downstream processing unit operation.",
                        },
                    },
                },
                "required": ["unit_operations", "process_size", "cost_breakdown", "target_compound"],
            }
        ],
        "stream": False,
        "function_call": "auto",  # Allows the model to determine when to call the function based on your guidance
        "max_tokens": 1000,
        "temperature": 0.2
    }