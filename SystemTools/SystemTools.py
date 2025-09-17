"""Reason for the module structure over a class structure:
 - Module behaves like a singleton class.
 - We will only ever require one instance of the cwd per run of the programme, and therefore require only one instance of the functions"""

import os
import json

cwd = os.getcwd()
config_filepath = os.path.join(cwd, "Config", "Config.json")
encoding_system = "utf-8"


def ensure_running_in_PaperScanner() -> None:
    """Makes sure that the code is being ran correctly from the project root, otherwise
    a lot of the file accessing will go wrong..."""
    
    if cwd.endswith("PaperScanner"):
        pass
    else:
        raise RuntimeError(f"""Error! Code is not being executed from the project root 
                           (from the PaperScanner folder directly)
                           Please adjust, or adjust the script to account for this.
                           Code is being ran from: [{cwd}] at the moment.""")
        
        
def check_file_exists() -> None:
    """Makes sure that the file does exist before we try accessing it..."""
    if os.path.exists(config_filepath):
        pass
    else:
        raise FileNotFoundError(f"""Error! Cannot find the config file in the specified path.
                                This is the specified path: [{config_filepath}]""")
        
        
def error_handling_middleman() -> None:
    """Bundler function - calls the error handlers, allows for cleaner error checking
    by the task-performing functions..."""
    
    """NOTE - There is a way to use a decorator (i.e. @pass_to_middleman) to include functions in a list,
    which is then passed to the middleman without needing to call each one here. We will avoid for now, 
    as project is small..."""
    ensure_running_in_PaperScanner()
    check_file_exists()
    pass

        
def load_config() -> dict:
    """Load in the conifg file as a dictionary..."""
    
    # Error handling...
    error_handling_middleman()
    
    # Task-performance...
    try:
        with open(config_filepath, "r") as file:
            config = json.load(file, encode=encoding_system)
    except json.JSONDecodeError:
        raise json.JSONDecodeError(f"""Error! Json decoding error whilst attempting to open {config_filepath}. 
                                   Encoding system is {encoding_system}""")
    except Exception as e:
        print(f"Unhandled error whilst trying to read the config json file!\n{e}")

    return config


def write_config(parameter_name: str, value_to_change_to) -> dict:
    """Change the configuration settings to analyse different PDF...
    
    Arguments:
        parameter_name (str): Name of the parameter that needs changing. If nested parameter, then use a dot string notation.
        value_to_change_to: Value to change the parameter to. Any type allowed.
        
    Returns:
        config (dict): The entire config in dict format. Redundant - as we overwrite the config file each time anyway."""
    
    # Error handling...
    error_handling_middleman()
        
    # Task-performance...
    try:
        with open(config_filepath, "w", encoding=encoding_system) as file:
            config = json.load(file)
        
        keys = parameter_name.split(".")
        
        if len(keys) > 1: # NOTE - Redundant, but increases readability. See if you can think why...
            config_section = config
            for key in keys[:-1]: # for all but the final member in the keys list... 
                if key in config_section:
                    config_section = config_section[key]
                else:
                    raise KeyError(f"""Error! The key in the inputted config filepath does not match to a value.
                                Here is the string filepath: {parameter_name}.
                                Here is the entirety of the config filepath: {config}
                                Here is the current key we are searching with: {key}
                                Here is the current working level of the config filepath we are searching in: {config_section}""")
            
            final_key = keys[-1]
            if final_key in config_section:
                config_section[final_key] = value_to_change_to
            else:
                raise KeyError(f"Error! The parameter {final_key} does not exist within this level of the config hierarchy: {config_section}")
        
        else:
            if keys[0] in config:
                config[keys[0]] = value_to_change_to
            else:
                raise KeyError(f"Error! The parameter {key[0]} does not exist within the first level of the config: ({config})")

        with open(config_filepath, "w", encoding=encoding_system) as file:
            json.dump(config, file, ensure_ascii=False, indent=4) # NOTE - Most modern systems can handle non-ascii (I will work with this assumption)...
    
    except json.JSONDecodeError:
        raise json.JSONDecodeError(f"Error decoding the JSON in {config_filepath}. Check the format please.")
    except Exception as e:
        raise RuntimeError(f"Error! Unhandled Error when trying to re-write the config file: {e}")
    
    return config