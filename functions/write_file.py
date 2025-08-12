import os
from google.genai.types import FunctionDeclaration, Schema, Type


def write_file(working_directory, file_path, content, verbose=False):

    if verbose:
        print(f"write_file({working_directory}, {file_path}, {content})")
    
    try:
    
        fullpath = os.path.join(working_directory, file_path)
            
        if verbose:
            print(f"fullpath: {fullpath}")    

        absolute_working_dir = os.path.abspath(working_directory)
        absolute_full_path = os.path.abspath(fullpath)


        if os.path.commonpath([absolute_working_dir, absolute_full_path]) != absolute_working_dir:
            return f'    Error: Cannot list "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.exists(absolute_full_path):
            # create the file
            with open(absolute_full_path, 'w') as file:
                file.write(content)
                return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

        else:
            # overwrite the file
            with open(absolute_full_path, 'w') as file:
                file.write(content)
                return f'Successfully overwrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'    Error: {e.message}'


schema_write_file = FunctionDeclaration(
    name="write_file",
    description="write content to a file, constained to the working directory",
    parameters=Schema(
        type=Type.OBJECT,
        properties={     
            "file_path": Schema(
                type=Type.STRING,
                 description="the file to write content to, relative to the working directory. If not provided, return an error",
            ),
            
            "content": Schema(
                type=Type.STRING,
                 description="the content to be written to file, constained to the working directory",
            ),
        },
    ),
)
