import os

def get_file_content(working_directory, file_path):
        #does coding magic to make the file path work
        working_file_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_file_abs, file_path))

        #returns boolean so that we can check if the path's with work out :)
        valid_target_file = os.path.commonpath([working_file_abs, target_file]) == working_file_abs
        if valid_target_file == False:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        #to check if the file is actually a file
        if os.path.isfile(target_file) == False:
            return f'Error: File not found or is not a regular file: "{file_path}"'

        #reads a file to return its content
        try:
            with open(target_file, "r") as f:
                file_content_string = f.read(10000)
                if f.read(1):
                    file_content_string += f'[...File "{file_path}" truncated at 10000 characters]'
        except:
            return f"problem with reading {file_path}"
        
        return file_content_string
