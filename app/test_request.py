import requests

try:
    r = requests.get("http://127.0.0.1:8000/")
    print(r.status_code, r.json())
except Exception as e:
    print("Erro:", e)
