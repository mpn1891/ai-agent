
import sys
import os
from google.genai import types

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import MAX_CHARS

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description= f"Returns up to {MAX_CHARS} of text from the specified file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to read file from, relative to the working directory (default is the working directory itself)",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Desired File to read",
            ),
            
        },
    ),
)

def get_file_content(working_directory, file_path):
    try:
        
        working_dir_abs = os.path.abspath(working_directory)
        file_dir = os.path.normpath(os.path.join(working_dir_abs,file_path))
        valid_file_dir = os.path.commonpath([working_dir_abs, file_dir]) == working_dir_abs
        
        if not valid_file_dir:
            f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        is_file = os.path.isfile(file_dir)
        if not is_file:
            f'Error: File not found or is not a regular file: "{file_path}"'
            
        with open(file_dir,"r") as f:
            content = f.read(MAX_CHARS)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                
        return content
    except Exception as err:
        return f"Error: Unexpected {err=}, {type(err)=}"
        
    
get_file_content('/home/matt/workspace/mpn1891/ai-agent/functions', '/home/matt/workspace/mpn1891/ai-agent/functions/get_file_contents.py')

    