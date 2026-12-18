#!/usr/bin/env python3
import urllib.request
import json
import re

url = "https://exam.sanand.workers.dev/tds-2026-09-ga6"
req = urllib.request.urlopen(url)
html = req.read().decode('utf-8')

print("Fetched GA6 page length:", len(html))
if "Open now" in html:
    print("Chart is OPEN right now!")
else:
    print("Chart is closed.")
