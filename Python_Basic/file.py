import requests

response = requests.get(
"https://api.github.com/repos/torvalds/linux"
)

data = response.json()

print(data["stargazers_count"])
