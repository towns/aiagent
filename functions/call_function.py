from google import genai
from google.genai import types


from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.run_python_file import run_python_file
from functions.write_file import write_file

def call_function(function_call_part, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")

    function_dict = { 
        "get_file_content": get_file_content,
        "get_files_info": get_files_info,
        "run_python_file": run_python_file,
        "write_file": write_file,
    }

    function_to_call = function_dict.get(function_call_part.name)

    
    if function_to_call is None:
        print(f" - Function {function_call_part.name} not found")
        return types.Content(
            role="tool",
            parts=[
                types.Part(
                    function_response=types.FunctionResponse(
                        name=function_call_part.name,
                        id=getattr(function_call_part, 'id', None),
                        response={"error": f"Unknown function: {function_call_part.name}"}
                    )
                )
            ]
        )
    else:
        function_result = function_to_call(**function_call_part.args)

        if verbose:
            print(f" - Function {function_call_part.name} result: {function_result}")

        return types.Content(
            role="tool",
            parts=[
                types.Part(
                    function_response=types.FunctionResponse(
                        name=function_call_part.name,
                        id=getattr(function_call_part, 'id', None),
                        response={"result": function_result}
                    )
                )
            ]
        )