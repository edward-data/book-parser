import re
import time
import requests
from bs4 import BeautifulSoup
import pandas as pd

RATING = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
rows = []
page = 1

while True:
    url = "https://books.toscrape.com/" if page == 1 else f"https://books.toscrape.com/catalogue/page-{page}.html"
    resp = requests.get(url, timeout=10)
    if resp.status_code == 404:
        break
    cards = BeautifulSoup(resp.text, "html.parser").select("article.product_pod")
    if not cards:
        break
    for card in cards:
        a = card.select_one("h3 a")
        price_text = card.select_one(".price_color").get_text(strip=True)
        rows.append({
            "Название": a["title"].strip(),
            "Ссылка": "https://books.toscrape.com/catalogue/" + a["href"],
            "Цена, GBP": float(re.sub(r"[^0-9.]", "", price_text)),
            "Рейтинг": RATING[card.select_one("p.star-rating")["class"][1]],
        })
    print(f"Страница {page}: {len(cards)} книг, всего {len(rows)}")
    page += 1
    time.sleep(0.3)

pd.DataFrame(rows).to_excel("books_all.xlsx", index=False)
print(f"Собрано {len(rows)} книг с {page-1} страниц. Файл: books_all.xlsx")
