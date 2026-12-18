import subprocess
res = subprocess.run(["python3", "fetch_chart.py"], capture_output=True, text=True)
print(res.stdout)
print(res.stderr)
with open("chart_data.html", "r") as f:
    print(f.read()[:1000])
