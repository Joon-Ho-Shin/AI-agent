from google.genai import types
import os

def get_files_info(working_directory, directory="."):
    working_dir_abs = os.path.abspath(working_directory) # get the absolute path of the working_directory
    
    target_dir = os.path.normpath(os.path.join(working_dir_abs, directory)) #Construct the full path to the target directory by calling 
                                                                        #os.path.join() with the absolute working_directory and the directory argument.

    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs #check if target_dir falls within the absolute working_directory path

    if not valid_target_dir: #target directory does not fall within the working directory
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(target_dir): #directory argument is not a directory
        return f'Error: "{directory}" is not a directory'

    try:
        items_target_dir = os.listdir(target_dir) # returns a list of the names of entries in the target directory

        items_list = []
        for item in items_target_dir:
            full_path = os.path.join(target_dir, item)
            path_size = os.path.getsize(full_path)
            path_valid = os.path.isdir(full_path)
        
            items_list.append(f"- {item}: file_size={path_size} bytes, is_dir={path_valid}")

        return "\n".join(items_list)
    except Exception as e:
        return f"Error: {e}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists the contents of a directory within the working directory, including whether each entry is a file or subdirectory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Path to the directory whose contents should be listed, relative to the working directory",
            ),
        },
        required=["directory"],
    ),
)