import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        full_path = os.path.normpath(os.path.join(working_dir_abs, file_path))

        valid_path = os.path.commonpath([working_dir_abs, full_path]) == working_dir_abs

        if valid_path is False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if os.path.isfile(full_path) is False:
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if full_path.endswith(".py") is False:
            return f'Error: "{file_path}" is not a Python file'

        command = ["python", full_path]

        if args is not None:
            command.extend(args)

        completed_process = subprocess.run(
            command, cwd=working_dir_abs, capture_output=True, timeout=30, text=True
        )

        if completed_process.returncode != 0:
            return f"Process exited with code {completed_process.returncode}"

        if len(completed_process.stdout) == 0 and len(completed_process.stderr) == 0:
            return "No output produced"

        return f"STDOUT: {completed_process.stdout} STDERR: {completed_process.stderr}"

    except Exception as err:
        return f"Error: executing Python file: {err}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file in the working directory, optionally with command-line arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="Optional list of command-line arguments to pass to the Python file.",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Single command-line argument.",
                ),
            ),
        },
        required=["file_path"],
    ),
)
