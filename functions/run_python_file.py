import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    
    working_dir_abs = os.path.abspath(working_directory) # get the absolute path of the working_directory
    
    full_path = os.path.normpath(os.path.join(working_dir_abs, file_path)) #Construct the full path to the target directory by calling 
                                                                            #os.path.join() with the absolute working_directory and the directory argument.
    
    valid_target_dir = os.path.commonpath([working_dir_abs, full_path]) == working_dir_abs #check if target_dir falls within the absolute working_directory path
    
    if not valid_target_dir: #target directory does not fall within the working directory
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(full_path): #directory argument is a file
        return f'Error: "{file_path}" does not exist or is not a regular file'
    
    if not full_path.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'
    
    command = ["python", full_path]

    if args:
        command.extend(args)

    try:
        process_result = subprocess.run(command,
                   cwd=working_dir_abs,
                   capture_output=True,
                   text=True,
                   timeout=30)
        output_strings = []
        if process_result.returncode != 0:
            output_strings.append(f"Process exited with code {process_result.returncode}")
        if not process_result.stdout and not process_result.stderr:
            output_strings.append("No output produced")
        else:
            if process_result.stdout:
                output_strings.append(f"STDOUT:\n{process_result.stdout}")
            if process_result.stderr:
                output_strings.append(f"STDERR:\n{process_result.stderr}")
        
        return "\n".join(output_strings)
    
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a specified Python file within the working directory and returns its output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="path to the Python file to run, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="optional list of arguments to pass to the Python script",
            ),
        },
        required=["file_path"], 
    ),
)