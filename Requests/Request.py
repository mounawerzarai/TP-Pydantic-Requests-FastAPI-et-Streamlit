"""""
import requests

url = "https://www.example.com"
response = requests.get(url)
print(response.status_code)
"""



"""""
import requests


data = {"name": "Salah", "message": "Hello!"}
url = "https://httpbin.org/post"

response = requests.post(url, json=data)
response_data = response.json()
print(response_data)
"""""

"""""
import requests
from bs4 import BeautifulSoup
url = "https://www.example.com"
response = requests.get(url)
soup = BeautifulSoup(response.content, "html.parser")
title = soup.title.text
content = soup.find("p").text
links = [a["href"] for a in soup.find_all("a")]
print(title, content, links)
"""""

import urllib.request
import urllib.parse

import urllib.request

req = urllib.request.Request("https://www.example.com", method="GET")

with urllib.request.urlopen(req) as response:
    html = response.read().decode("utf-8")

print(html)