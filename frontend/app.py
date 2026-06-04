import requests

response = requests.get("http://backend:5000")
print("Frontend got response:", response.text)
