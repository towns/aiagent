import os
import subprocess
from google.genai.types import FunctionDeclaration, Schema, Type

MAX_RUN = 30


def run_python_file(working_directory, file_path, verbose=False, args=[]):
    # if the file_path is outside the working dir, return a string error
    fullpath = os.path.join(working_directory, file_path)
        
    try:
        if verbose:
            print(f"fullpath: {fullpath}")    

        absolute_working_dir = os.path.abspath(working_directory)
        absolute_full_path = os.path.abspath(fullpath)


        if os.path.commonpath([absolute_working_dir, absolute_full_path]) != absolute_working_dir:
            return f'    Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
            
        if not os.path.exists(absolute_full_path):
            return f'Error: File "{file_path}" not found.'
            
        if not absolute_full_path.endswith('.py'):
            return f'Error: File "{file_path}" is not a Python file.'
        


        # run the python file
        result = subprocess.run(['python', absolute_full_path, *args], timeout=MAX_RUN, capture_output=True, text=True)
        
        if result.returncode != 0:
            return f"Error: process exited with code {result.returncode}"
        else:
            if len(result.stdout) > 0 or len(result.stderr) > 0:
                results = f"STDOUT: {result.stdout} \nSTDERR: {result.stderr}"
            else:
                results = f"No output produced"

            if verbose:
                print(results)
            return results
    except Exception as e:
        return f"Error: {e.message}"



schema_run_python_file = FunctionDeclaration(
    name="run_python_file",
    description="""Executes a Python script. If the user's request is a simple command like "run main.py", you should assume no arguments are needed and execute the file. Only use the 'args' parameter when the user explicitly provides arguments.""",
    parameters=Schema(
        type=Type.OBJECT,
        properties={
            "file_path": Schema(
                type=Type.STRING,
                description="The path to the Python file to execute, relative to the current working directory. The path must be a valid file name.",
            ),
            "args": Schema(
                type=Type.ARRAY,
                description="A list of string arguments to pass to the python file. This parameter is optional and should be omitted if no arguments are needed.",
                items=Schema(type=Type.STRING),
            ),
        },
        required=["file_path"]
    ),
)

    
    
    
    
    
    
    
    
    