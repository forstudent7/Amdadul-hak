import requests
from bs4 import BeautifulSoup

url = "https://example.com"

response = requests.get(url)

soup = BeautifulSoup(
    response.text,
    "html.parser"
)

print("Website Title:")
print(soup.title.text)

print("Website Headings:")

for heading in soup.find_all("h1"):
    print(heading.text)

print("Website Links:")

for link in soup.find_all("a"):
    print(link.get("href"))

print("Web Scraping Completed")
