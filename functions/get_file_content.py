import os
from google.genai.types import FunctionDeclaration, Schema, Type

MAX_CHARS = 10000

def get_file_content(working_directory, file_path, verbose=False):
    try:
        fullpath = os.path.join(working_directory, file_path)
        
        if verbose:
            print(f"fullpath: {fullpath}")    

        absolute_working_dir = os.path.abspath(working_directory)
        absolute_full_path = os.path.abspath(fullpath)

        # check if the file is outside the working directory
        if os.path.commonpath([absolute_working_dir, absolute_full_path]) != absolute_working_dir:
            return f'    Error: Cannot list "{file_path}" as it is outside the permitted working directory'

        # check if the file is a directory
        print(f"{absolute_full_path} is a file: {os.path.isfile(absolute_full_path)}")

        if not os.path.isfile(absolute_full_path):
            return f'    Error: "{file_path}" is not a file'

        # read the file
        with open(absolute_full_path, 'r') as file:
            large_file = (os.path.getsize(absolute_full_path) > MAX_CHARS)
            data = file.read(MAX_CHARS)
            if large_file:
                data += f"\n[...File {absolute_full_path} truncated at {MAX_CHARS} characters]"

            if verbose: 
                print(data)
            return data
    

    except Exception as e:
        return f"    Error: {e.message}"

'''
def test():
    #working_directory = "/Users/jtownsend/workspace/github.com/towns/aiagent"
    print(get_file_content("calculator", "lorem.txt"))

test()
'''

schema_get_file_content = FunctionDeclaration(
    name="get_file_content",
    description="get the content of a file constained to the working directory",
    parameters=Schema(
        type=Type.OBJECT,
        properties={
            "file_path": Schema(
                type=Type.STRING,
                description="The file to get content from, relative to the working directory.",
           ),
        },
    ),
)