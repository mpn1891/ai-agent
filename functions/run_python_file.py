import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description= f"Run a specific python file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to run the python file from, relative to the working directory (default is the working directory itself)",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Desired File to run",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="arguments to include for the specific file/function calls",
                items=types.Schema(type=types.Type.STRING),
            ),
            
        },
    ),
)


def run_python_file(working_directory, file_path, args=None):
    
    try:
        working_dir_abs = os.path.abspath(working_directory)
        file_dir = os.path.normpath(os.path.join(working_dir_abs,file_path))
        valid_file_dir = os.path.commonpath([working_dir_abs, file_dir]) == working_dir_abs
        
        if not valid_file_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        is_file = os.path.isfile(file_dir)
        if not is_file:
            return f'Error: "{file_path}" does not exist or is not a regular file'
            
        if file_path[-3:] != '.py':
            return f'Error: "{file_path}" is not a Python file'
            
        command = ["python", file_dir]
        if args != None:
            command.extend(args)

        
        completed_process = subprocess.run(command,capture_output=True,text=True,timeout=30,cwd =working_dir_abs)

        r_code = completed_process.returncode
        r_string = ''
        if r_code != 0:
            r_string += f"Process exited with code {r_code}"
        if completed_process.stdout=='' and completed_process.stderr=='':
            "No output produced"
        r_string += f'STDOUT: {completed_process.stdout}STDERR: {completed_process.stderr}'
        return r_string

                
    except Exception as err:
        return f"Error: Unexpected {err=}, {type(err)=}"
    