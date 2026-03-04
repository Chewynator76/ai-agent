import os
import subprocess
from google import genai
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    #does coding magic to make the file path work
    working_file_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_file_abs, file_path))

    #returns boolean so that we can check if the path's with work out :)
    valid_target_file = os.path.commonpath([working_file_abs, target_file]) == working_file_abs
    if valid_target_file == False:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    #to check if the file is actually a file
    if os.path.isfile(target_file) == False:
        return f'Error: "{file_path}" does not exist or is not a regular file'
    
    #checks if the file is a python file
    if file_path.endswith(".py") == False:
        return f'Error: "{file_path}" is not a Python file'
    
    #now we're done with all the checks and can actually run a python file 'O'
    command = ["python", target_file]
    if args != None:
        command.extend(args)
    output_str = ""

    try: 
        command_run = subprocess.run(command, cwd=working_file_abs, capture_output=True, timeout=30, text=True)
        if command_run.returncode != 0:
            output_str += "Process exited with code " + str(command_run.returncode) + "\n"
        if command_run.stdout == "" and command_run.stderr == "":
            output_str += "No output produced\n"
        if command_run.stdout != "":
            output_str += "STDOUT:" + command_run.stdout + "\n"
        if command_run.stderr != "":
            output_str += "STDERR:" + command_run.stderr + "\n"
    except:
        return f"Error: failure when running {file_path}"
    
    return output_str.rstrip("\n")

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes python files with optional arguments, returning data on the success of the operation",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the python file we want to run, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                ),
                description="One or more strings to serve as arguments for the python file we run, by default it equals None",
            ),
        },
    ),
)
