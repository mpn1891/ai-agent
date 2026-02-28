import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description= f"Write to a file at the specified filepath, with the specified contents",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to write file from, relative to the working directory (default is the working directory itself)",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Desired File to write to",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            ),
            
        },
    ),
)


def write_file(working_directory, file_path, content):
    print(f'working_directory {working_directory} file_path {file_path} content {content}')
    
    try:
        working_dir_abs = os.path.abspath(working_directory)
        
        file_dir = os.path.normpath(os.path.join(working_dir_abs,file_path))
        valid_file_dir = os.path.commonpath([working_dir_abs, file_dir]) == working_dir_abs
        print ( working_dir_abs, file_dir)
        
        if not valid_file_dir:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        is_dir = os.path.isdir(file_dir)
        if is_dir:
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        os.makedirs(working_dir_abs, exist_ok=True) 

        with open(file_dir,'w') as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as err:
        return f"Error: Unexpected {err=}, {type(err)=}"
        
        
    