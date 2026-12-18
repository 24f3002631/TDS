import os
import subprocess

result = subprocess.run(["python3", "run_fetch.py"], capture_output=True, text=True)
print(result.stdout)
print(result.stderr)
