import requests

API_KEY = "7787b513fb52be7aecfbfb9820a37da9"

url = f"https://api.themoviedb.org/3/movie/550?api_key={API_KEY}"

response = requests.get(url)

print(response.status_code)
print(response.json())