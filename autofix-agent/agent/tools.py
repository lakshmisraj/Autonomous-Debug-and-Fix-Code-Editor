import subprocess
from pathlib import Path

PROJECT_DIR = Path("sample_project")

def run_tests():
    result = subprocess.run(
        ["pytest", str(PROJECT_DIR)],
        capture_output=True,
        text=True
    )
    return result.stdout + result.stderr

def read_file(path):
    return Path(path).read_text()

def write_file(path, content):
    Path(path).write_text(content)