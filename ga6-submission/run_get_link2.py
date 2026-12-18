import os
import subprocess

res = subprocess.run(["python3", "get_link.py"], capture_output=True, text=True)
print("STDOUT:", res.stdout)
print("STDERR:", res.stderr)
