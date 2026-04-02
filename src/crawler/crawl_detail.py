# src/crawler/crawl_detail.py

import requests
from bs4 import BeautifulSoup
from crawler.utils import clean_text


# ===== MAIN FUNCTION =====
def crawl_detail(url):
    headers = {"User-Agent": "Mozilla/5.0"}

    try:
        res = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(res.text, "html.parser")
    except Exception as e:
        print(f"Request error: {url}")
        return None

    data = {}

    # ===== NAME + PRICE =====
    try:
        title_tag = soup.select_one(".title h1")

        if not title_tag:
            return None

        title = clean_text(title_tag.get_text())

        if "-" in title:
            name, price_text = title.split("-", 1)
            data["name"] = name.strip()
            data["price_text"] = price_text.strip()
        else:
            data["name"] = title
            data["price_text"] = None

    except:
        return None

    # ===== URL =====
    data["url"] = url

    # ===== SPECS =====
    rows = soup.select(".box_car_detail .row")

    for value in soup.select(".txt_input"):
        val = value.get_text(strip=True)

        label = value.find_previous("label") or value.find_previous(class_="label")
        if not label:
            continue

        key = label.get_text(strip=True).replace(":", "")
        data[key] = val

    return data