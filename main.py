import requests
from bs4 import BeautifulSoup

def getNewsHeadline():
    page = requests.get("https://www.bbc.com/news")
    soup = BeautifulSoup(page.content,"html.parser")
    for p in soup.find_all("p"):
        break # Get the first p and stop
    return p.text

print("Hello Stephen, here is the news today: ")
print(getNewsHeadline())