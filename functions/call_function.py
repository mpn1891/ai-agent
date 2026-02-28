from google import genai
from google.genai import types

from functions.get_files_info import get_files_info,schema_get_files_info
from functions.get_file_content import get_file_content,schema_get_file_content
from functions.write_file import write_file,schema_write_file
from functions.run_python_file import run_python_file,schema_run_python_file

available_functions = types.Tool(
    function_declarations=[schema_get_files_info, schema_get_file_content,schema_write_file,schema_run_python_file],
    )

def call_function(function_call, verbose=False):
    
    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")
        
    function_map = {
    "get_file_content": get_file_content,
    "write_file": write_file,
    "run_python_file": run_python_file,
    "get_files_info": get_files_info,
    }
    
    f_name = function_call.name or ""

    if not (f_name in function_map):
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=f_name,
                    response={"error": f"Unknown function: {f_name}"},
                )
            ],
        )
    
    args = dict(function_call.args) if function_call.args else {}
    args['working_directory'] = "./calculator"
    
    f_result = function_map[f_name](**args)
    
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=f_name,
                response={"result": f_result},
            )
        ],
    )  
    print(f"-> {f_result.parts[0].function_response.response}")

    