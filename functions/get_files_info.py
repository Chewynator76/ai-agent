import os
from google import genai
from google.genai import types


def get_files_info(working_directory, directory="."):
    #does coding magic to make the directory path work
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))

    #returns boolean so that we can check if the path's with work out :)
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    if valid_target_dir == False:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    
    #to check if the directory is actually a directory
    if os.path.isdir(target_dir) == False:
        return f'Error: "{directory}" is not a directory'
    
    # iterates over everything in the target directory to return useful data
    return_str = []
    dir_list = os.listdir(target_dir)
    for file in dir_list:
        try:
            temp_file_dir = os.path.join(target_dir, file)
            temp_file_size = os.path.getsize(temp_file_dir)
            temp_is_dir = os.path.isdir(temp_file_dir)
            return_str.append(f"- {file}: file_size={temp_file_size} bytes, is_dir={temp_is_dir}")
        except:
            return "Error: failure in standard_library_calls"


    return "\n".join(return_str)

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)