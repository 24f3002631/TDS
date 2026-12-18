import subprocess
res = subprocess.run(["python3", "fetch_direct.py"], capture_output=True, text=True)
print(res.stdout)
print(res.stderr)
