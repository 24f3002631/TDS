import os
import subprocess

result = subprocess.run(["python3", "fetch_chart.py"], capture_output=True, text=True)
print("STDOUT:", result.stdout)
print("STDERR:", result.stderr)

if os.path.exists("chart_data.html"):
    with open("chart_data.html") as f:
        content = f.read()
    print("Length of chart_data.html:", len(content))
    print("First 1000 chars:\n", content[:1000])
