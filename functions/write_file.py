import os
from google.genai import types

def write_file(working_directory, file_path, content):

    working_dir_abs = os.path.abspath(working_directory) # get the absolute path of the working_directory
    
    full_path = os.path.normpath(os.path.join(working_dir_abs, file_path)) #Construct the full path to the target directory by calling 
                                                                            #os.path.join() with the absolute working_directory and the directory argument.
    
    valid_target_dir = os.path.commonpath([working_dir_abs, full_path]) == working_dir_abs #check if target_dir falls within the absolute working_directory path
    
    if not valid_target_dir: #target directory does not fall within the working directory
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    if os.path.isdir(full_path): #directory argument is a directory
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    
    if os.path.dirname(full_path):
        os.makedirs(os.path.dirname(full_path), exist_ok= True)

    try:
        with open(full_path, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="writes text content to a specified file within the working directory, overwriting if needed",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="relative path to the file in the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="text content to write",
            ),
        },
        required=["file_path", "content"], 
    ),
)