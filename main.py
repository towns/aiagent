import os
import sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.call_function import call_function

system_prompt = "You are a helpful AI coding agent.\
When a user asks a question or makes a request, make a function call plan.\
You can perform the following operations:\
- List files and directories\
- Read file contents\
- Execute Python files with optional arguments\
- Write or overwrite files\
All paths you provide should be relative to the working directory.\
You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.\
Once you have a function call plan, execute that plan until you find a solid answer"    


system_prompt2 = "You are a helpful AI coding agent.\
When a user asks a question or makes a request, make a function call plan.\
You can perform the following operations:\
- List files and directories\
- Read file contents\
- Execute Python files with optional arguments\
- Write or overwrite files\
All paths you provide should be relative to the working directory.\
You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.\
Once you have a function call plan, follow that plan to get a good answer. If you don't have a good final answer, make another plan and follow that."    



def handle_function_calls(function_calls, working_directory, verbose):
    function_results = []
    if verbose:
        print(f"handle_function_calls: {function_calls}")

    # call each function in the function calls list
    for function_call_part in function_calls:
        # add our working directory and verbose flag to the function call
        if verbose:
            print(f"Function call: {function_call_part.name}")
            print(f"working_directory: {working_directory}, verbose: {verbose}")
        
        function_call_part.args["working_directory"] = working_directory
        function_call_part.args["verbose"] = verbose

        # call the function
        function_result = call_function(function_call_part, verbose)
    
        if verbose:
            print(f"Function result: {function_result.parts[0].function_response.response}")

        function_results.append(function_result)

    # Return each function response as a separate Content message
    content_messages = []
    for function_result in function_results:
        if verbose:
            print(f"--> function_result type: {type(function_result)}")
            print(f"--> function_result: {function_result}")    
        
        if verbose:
            print(f"**Function result: {function_result.parts[0].function_response.response}")
        
        # Each function response should be its own Content message
        content_messages.append(function_result)
    
    return content_messages

def main():
    argument_count = len(sys.argv)
    
    match argument_count:
        case 1:
            print(f"Usage: {sys.argv[0]} <prompt>")
            sys.exit(1)
        case 2:
            prompt = sys.argv[1]
            verbose = False
            
        case 3:
            prompt = sys.argv[1]
            if(sys.argv[2] == "--verbose"):
                print(f"Verbose mode enabled")
                verbose = True    
        case _:
            print(f"Usage: {sys.argv[0]} <prompt>")
            sys.exit(1)

    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    working_directory = os.getenv("WORKING_DIR")
    max_iterations = int(os.getenv("MAX_ITERATIONS")
                         )
    client = genai.Client(api_key=api_key)
    
    available_functions = types.Tool(
        function_declarations = [
            schema_get_file_content,
            schema_get_files_info,
            schema_run_python_file,
            schema_write_file
        ]    
    )

    messages = [
        types.Content(
            role="user",
            parts=[types.Part(text=prompt)]
        )
    ]

    try:
        if verbose:
            print(f"User prompt: {prompt}")

        # make call to LLM 
        try :
            for i in range(max_iterations):
                if verbose:
                    print(f"Iteration {i}")
                else:
                    print(f".")

                response = client.models.generate_content(
                    model="gemini-2.0-flash-001",
                    contents=messages,
                    config=types.GenerateContentConfig(
                    tools=[available_functions],
                    system_instruction=system_prompt2),
                )

                if response.function_calls:
                    # Add the assistant's message with function calls to conversation history
                    messages.append(response.candidates[0].content)
                    
                    tool_contents = handle_function_calls(response.function_calls, working_directory, verbose)
                    
                    # Add each function response as a separate message
                    for tool_content in tool_contents:
                        messages.append(tool_content)
                                                    
                    if verbose:
                        print(f"Tool contents: {tool_contents}")
                        print(f"Number of function calls made: {len(response.function_calls)}")
                else:
                    # No function calls, add the assistant's response
                    if verbose:
                        print("No function calls - adding model response")
                    messages.append(
                        types.Content(
                            role="model",
                            parts=[types.Part(text=response.text)]
                        )
                    )

                if verbose:
                    print(f"Response: {response.candidates[0].finish_reason}")
                    print(f"Response: {response.text}")

                # Check if we should stop - only stop if there are no function calls AND finish reason is STOP
                if (response.candidates and 
                    response.candidates[0].finish_reason == types.FinishReason.STOP and 
                    not response.function_calls):
                    if verbose:
                        print(f"Task completed. Finish reason={response.candidates[0].finish_reason}")
                        print("No more function calls needed, stopping.")
                    break

        except Exception as e:
            print(f"===> Error: {e}")
            sys.exit(1)

        print(f"Final Response: {response.text}")

        # Print final response if we completed all iterations
        if verbose:
            print(f"Completed all {max_iterations} iterations")
        
        # Print usage metadata if available
        if hasattr(response, 'usage_metadata') and verbose:
            print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
