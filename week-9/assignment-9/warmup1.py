import requests

url = "https://api.agify.io/?name=michael"
response = requests.get(url)

data = response.json()

print(f"Status code: {response.status_code}")
print(f"Response: {data}")
