import urllib.request
import json

url = "https://exam.sanand.workers.dev/questionData?email=24f3002631%40ds.study.iitm.ac.in&quizSign=v2.1797260334.SggGie%2BVVd8AGlC7d93MWK8cUpT4%2BTXeuR9Cpws8vkyacREfHirlAvv17961PGtMwl4KpF4F0QUjS0DzEB9Ahz2kqrgD%2FvXn0ReD6SmMe5oXYSDi3rH8ArNN7%2BCsS55PDJtTfkGcM%2BVdLIMsok%2Bp1zuGOtJUfILp%2BliycTUXuB857oIYOmjRgU00JReLTUvP5ttGhAOoKf8QcIG%2BVYa%2F96kRPOHZAYdMvl0oAhqjMrflIlkaHSSAr0ZYlA9qMcUuciln3gftNQbZQdJo55uN6tslVITjsmNt58sCC4IaliZqb1dTmIPPJHNCBxBAlRPtpOyOc7l4338CzoWby1feVw%3D%3D&questionId=q-night-chart-server"

req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
try:
    with urllib.request.urlopen(req) as response:
        data = response.read().decode('utf-8')
        print("Fetched data successfully:")
        print(data[:500])
        with open("chart_data.html", "w") as f:
            f.write(data)
except Exception as e:
    print("Error fetching:", e)
