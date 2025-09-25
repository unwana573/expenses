import requests 

url = "https://dog.ceo/api/breeds/image/random"

response = requests.get(url)

data = response.json()

image_url = data["message"]

print("Random Dog Image URL:", image_url)
