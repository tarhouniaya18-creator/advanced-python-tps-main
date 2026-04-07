import requests
from bs4 import BeautifulSoup
import pandas as pd

URL = "https://quotes.toscrape.com"

def scrape_quotes():
    quotes = []
    page = 1
    while True:
        response = requests.get(f"{URL}/page/{page}/")
        soup = BeautifulSoup(response.text, "html.parser")
        items = soup.select(".quote")
        if not items:
            break
        for item in items:
            quotes.append({
                "text": item.select_one(".text").get_text(),
                "author": item.select_one(".author").get_text(),
                "tags": [t.get_text() for t in item.select(".tag")]
            })
        page += 1
    return quotes

if __name__ == "__main__":
    data = scrape_quotes()
    df = pd.DataFrame(data)
    df.to_csv("quotes.csv", index=False)
    print(f"{len(df)} quotes sauvegardées dans quotes.csv")