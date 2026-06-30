import urllib.request
import json

url = "https://jsonplaceholder.typicode.com/users"

response = urllib.request.urlopen(url)

users = json.loads(response.read())

print("User Names")

for user in users:
    print(user["name"])