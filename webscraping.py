

import requests
from bs4 import BeautifulSoup
import pandas as pd

url = "https://quotes.toscrape.com/"
response = requests.get(url)

print("Status Code:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

quotes = []
authors = []

for quote in soup.find_all("span", class_="text"):
    quotes.append(quote.text)

for author in soup.find_all("small", class_="author"):
    authors.append(author.text)

print("Quotes Found:", len(quotes))
print("Authors Found:", len(authors))

df = pd.DataFrame({
    "Quote": quotes,
    "Author": authors
})

df.to_csv("quotes.csv", index=False)

print(df.head())
print("Data saved to quotes.csv")