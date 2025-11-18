import requests

url = "https://www.google.com"

try:
    r = requests.get(url)
    print("Status:", r.status_code)
except:
    print("Site is unreachable")
