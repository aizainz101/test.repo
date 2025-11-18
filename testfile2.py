import requests

domain = "example.com"
wordlist = ["www", "mail", "dev", "test"]

for sub in wordlist:
    url = f"http://{sub}.{domain}"
    try:
        requests.get(url, timeout=1)
        print("[+] Found:", url)
    except:
        pass
