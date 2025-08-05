import requests
from bs4 import BeautifulSoup

def check_ebay(card_name):
    url = f"https://www.ebay.fr/sch/i.html?_nkw={card_name.replace(' ', '+')}"
    headers = {"User-Agent": "Mozilla/5.0"}
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')

    results = []
    for item in soup.select(".s-item"):
        title_tag = item.select_one(".s-item__title")
        price_tag = item.select_one(".s-item__price")
        link_tag = item.select_one(".s-item__link")
        if title_tag and price_tag and link_tag:
            results.append({
                "site": "eBay",
                "title": title_tag.text,
                "price": price_tag.text,
                "link": link_tag["href"]
            })
    return results
