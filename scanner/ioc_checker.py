import requests

def check_ioc(ip):
    url = "https://threatfox-api.abuse.ch/api/v1/"
    payload = {"query": "search_ioc", "search_term": ip}

    r = requests.post(url, json=payload)
    data = r.json()

    return len(data.get("data", [])) > 0
