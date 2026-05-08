import os
from config import CHARACTER_LIMIT
from google.genai import types

def get_file_content(working_directory, file_path):
    
    working_dir_abs = os.path.abspath(working_directory) # get the absolute path of the working_directory
    
    target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path)) #Construct the full path to the target directory by calling 
                                                                            #os.path.join() with the absolute working_directory and the directory argument.
    
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs #check if target_dir falls within the absolute working_directory path
    
    if not valid_target_dir: #target directory does not fall within the working directory
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(target_dir): #directory argument is not a file
        return f'Error: File not found or is not a regular file: "{file_path}"'
    
    

    try:
        with open(target_dir, "r") as f:
            content = f.read(CHARACTER_LIMIT)
            if f.read(1):
                content += f'[...File "{file_path}" truncated at {CHARACTER_LIMIT} characters]'
        return content
    except Exception as e:
        return f"Error: {e}"
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads contents of a specified file within the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="relative path to the file in the working directory",
            ),
        },
        required=["file_path"], 
    ),
)