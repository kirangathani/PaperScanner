def get_conversion_request(extracted_json: str) -> dict:    
    return {
        "model": "llama3.2-11b-vision",
        "messages": [
            {
                "role": "user",
                "content": (
                    f"Convert the following JSON data into separate facility-specific JSON objects. "
                    f"Create one object per unique facility, following these strict rules:\n\n"
                    f"1. For arrays in the input with multiple entries (index 0, 1, etc.), each index represents data for a different facility\n"
                    f"2. When a field has a single value in an array (e.g., currencies[0]), use that value for all facilities\n"
                    f"3. For product_capacity objects with named facilities, match the facility name with the corresponding country\n"
                    f"4. Return an array of objects, where each object follows this exact structure:\n\n"
                    f"{{\n"
                    f"    \"country\": \"\",            // Single string, not array\n"
                    f"    \"currency\": \"\",           // Single string, not array\n"
                    f"    \"target_compound\": \"\",    // Single string, not array\n"
                    f"    \"biomass_capacity\": null,   // Single number or null, not array\n"
                    f"    \"product_capacity\": 0.0,    // Single number\n"
                    f"    \"facility_area\": 0.0,       // Single number\n"
                    f"    \"plant_lifespan\": 0,        // Single integer\n"
                    f"    \"capex_units\": \"\",        // Single string\n"
                    f"    \"capex_breakdown\": {{\n"
                    f"        \"equipment_name\": 0.0   // Key-value pairs from corresponding index\n"
                    f"    }},\n"
                    f"    \"opex_units\": \"\",         // Single string\n"
                    f"    \"opex_breakdown\": {{\n"
                    f"        \"cost_name\": 0.0        // Key-value pairs from corresponding index\n"
                    f"    }}\n"
                    f"}}\n\n"
                    f"Return ONLY a JSON array containing these objects, with no additional text or formatting.\n\n"
                    f"Input JSON:\n{extracted_json}"
                )
            }
        ],
        "temperature": 0.0,  # Set to 0 for deterministic output
        "max_tokens": 2000
    }