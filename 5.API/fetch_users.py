import urllib.request
import json

url = "https://jsonplaceholder.typicode.com/users"

response = urllib.request.urlopen(url)

data = json.loads(response.read())

print(data)