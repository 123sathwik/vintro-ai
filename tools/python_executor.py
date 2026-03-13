import subprocess
import tempfile
import os

def run_python(code):
    """
    Executes Python code in a subprocess and returns the output.
    """
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            suffix=".py",
            delete=False
        ) as file:
            file.write(code)
            filename = file.name

        try:
            result = subprocess.check_output(
                ["python", filename],
                stderr=subprocess.STDOUT,
                timeout=30 # Safety timeout
            )
            return result.decode()
        finally:
            # Clean up the temporary file
            if os.path.exists(filename):
                os.remove(filename)

    except subprocess.TimeoutExpired:
        return "Python execution error: Timeout after 30 seconds"
    except Exception as e:
        return f"Python execution error: {e}"
