import os

def write_file(working_directory, file_path, content):
    #does coding magic to make the file path work
    working_file_abs = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_file_abs, file_path))

    #to check if the file is actually a file
    if os.path.isdir(target_file):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    #returns boolean so that we can check if the path's with work out :)
    valid_target_file = os.path.commonpath([working_file_abs, target_file]) == working_file_abs
    if valid_target_file == False:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    #the proverbial 'fun' part
    dir_path = os.path.dirname(target_file)
    make_needed_dirs = os.makedirs(dir_path, exist_ok=True)

    try:
        with open(target_file, "w") as f:
            f.write(content)
    except:
        return f"Error: attempt to write in {file_path} failed."
        
    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'