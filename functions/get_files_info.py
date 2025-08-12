import os
from google.genai.types import FunctionDeclaration, Schema, Type


def get_files_info(working_directory, directory=".", verbose=False):
    try: 
        if verbose:
            print(f"working_directory: {working_directory}")
            print(f"directory: {directory}")

        fullpath = os.path.join(working_directory, directory)
        
        if verbose:
            print(f"fullpath: {fullpath}")

        absolute_working_dir = os.path.abspath(working_directory)
        absolute_full_path = os.path.abspath(fullpath)

        if os.path.commonpath([absolute_working_dir, absolute_full_path]) != absolute_working_dir:
            return f'    Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if not os.path.isdir(absolute_full_path):
            return f'    Error: "{directory}" is not a directory'

        if verbose:
            print(f"absolute_full_path: {absolute_full_path}")

        files = os.listdir(absolute_full_path)
        content_string = ""
        for file in files:
            file_path = os.path.join(absolute_full_path, file)
            if verbose:
                print(f"file_path: {file_path}")
            file_size = os.path.getsize(file_path)
            is_directory = os.path.isdir(file_path)
            content_string += f"- {file}: file_size={file_size} bytes, is_dir={is_directory}\n"

        if verbose:
            print(f"{content_string}")
        return content_string

    except Exception as e:
        return f"    Error: {e.message}"

schema_get_files_info = FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=Schema(
        type=Type.OBJECT,
        properties={
            "directory": Schema(
                type=Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
