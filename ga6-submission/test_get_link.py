import subprocess
res = subprocess.run(["python3", "get_link.py"], capture_output=True, text=True)
print(res.stdout)
print(res.stderr)
