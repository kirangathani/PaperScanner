def get_api_request(paper: str) -> dict:
    return {
        "model": "llama3.2-11b-vision",
        "messages": [
            {
                "role": "user",
                "content": (
                    f"Extract key information from this techno-economic assessment paper. "
                    f"Provide a JSON response with the following structure for EACH assessment in the paper. "
                    f"If multiple assessments exist (e.g., different countries or scenarios), create separate entries in each array.\n\n"
                    f"Return ONLY values explicitly mentioned in the paper. Use `null` for missing values. "
                    f"Do not infer or calculate values. Format the response as follows:\n\n"
                    f"{{"
                    f"    \"countries\": [\"string\"], // Country where each assessment was conducted\n"
                    f"    \"currencies\": [\"string\"], // Currency used in each assessment\n"
                    f"    \"target_compounds\": [\"string\"], // High-value compound being produced\n"
                    f"    \"biomass_capacity\": [null], // Plant size in tonnes of biomass/year\n"
                    f"    \"product_capacity\": [null], // Plant size in kg of product/year (use actual value even if < 1 tonne)\n"
                    f"    \"facility_area\": [null], // Total land area in hectares\n"
                    f"    \"capex_breakdown\": [ // Array of objects, one per assessment\n"
                    f"        {{ // Keys are unit operations, values are their capital costs\n"
                    f"            \"unit_operation_name\": null\n"
                    f"        }}\n"
                    f"    ],\n"
                    f"    \"capex_units\": [\"string\"], // Units for capital costs (e.g., 'euros/hectare', 'million euros')\n"
                    f"    \"plant_lifespans\": [null], // Expected plant lifetime in years\n"
                    f"    \"opex_breakdown\": [ // Array of objects, one per assessment\n"
                    f"        {{ // Keys are cost components, values are yearly costs\n"
                    f"            \"cost_component\": null\n"
                    f"        }}\n"
                    f"    ],\n"
                    f"    \"opex_units\": [\"string\"] // Units for operational costs (e.g., 'euros/year')\n"
                    f"}}\n\n"
                    f"Important instructions:\n"
                    f"1. Maintain parallel arrays - each index across all arrays should correspond to the same assessment\n"
                    f"2. For cost breakdowns, only include values explicitly stated in the paper\n"
                    f"3. Report product capacity in kg/year even if less than 1 tonne\n"
                    f"4. Ensure all costs are in the paper's original currency and units\n"
                    f"5. Convert all land areas to hectares if given in different units\n\n"
                    f"Paper text:\n\n{paper}"
                ),
            }
        ],
        "functions": [
            {
                "name": "extract_tem_data",
                "description": "Extracts comprehensive techno-economic assessment data from scientific papers",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "countries": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "Countries where the assessments were conducted"
                        },
                        "currencies": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "Currencies used in the assessments"
                        },
                        "target_compounds": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "High-value compounds being produced"
                        },
                        "biomass_capacity": {
                            "type": "array",
                            "items": {"type": ["number", "null"]},
                            "description": "Plant sizes in tonnes of biomass per year"
                        },
                        "product_capacity": {
                            "type": "array",
                            "items": {"type": ["number", "null"]},
                            "description": "Plant sizes in kg of product per year"
                        },
                        "facility_area": {
                            "type": "array",
                            "items": {"type": ["number", "null"]},
                            "description": "Total land area in hectares"
                        },
                        "capex_breakdown": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "additionalProperties": {"type": ["number", "null"]}
                            },
                            "description": "Capital cost breakdowns by unit operation"
                        },
                        "capex_units": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "Units for capital expenditure values"
                        },
                        "plant_lifespans": {
                            "type": "array",
                            "items": {"type": ["integer", "null"]},
                            "description": "Expected plant lifetimes in years"
                        },
                        "opex_breakdown": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "additionalProperties": {"type": ["number", "null"]}
                            },
                            "description": "Yearly operational cost breakdowns"
                        },
                        "opex_units": {
                            "type": "array",
                            "items": {"type": "string"},
                            "description": "Units for operational expenditure values"
                        }
                    },
                    "required": [
                        "countries", "currencies", "target_compounds",
                        "biomass_capacity", "product_capacity", "facility_area",
                        "capex_breakdown", "capex_units", "plant_lifespans",
                        "opex_breakdown", "opex_units"
                    ]
                }
            }
        ],
        "stream": False,
        "function_call": "auto",
        "max_tokens": 1000,
        "temperature": 0.2
    }