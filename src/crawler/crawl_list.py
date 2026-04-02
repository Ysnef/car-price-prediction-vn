# src/crawler/crawl_list.py

import requests
import time
from bs4 import BeautifulSoup


BASE_URL = "https://bonbanh.com"

session = requests.Session()

def get_links(page):
    headers = {"User-Agent": "Mozilla/5.0"}
    list_url = f"{BASE_URL}/oto?page={page}"
    

    try:
        res = requests.get(list_url, headers=headers, timeout=10)
        time.sleep(1)
        print(res.status_code)
        if res.status_code != 200:
            print(f"Failed page {page}")
            return []

        soup = BeautifulSoup(res.text, "html.parser")

    except Exception as e:
        print(f"Request error page {page}")
        return []

    items = soup.select(".car-item a[itemprop='url']")

    links = []

    for item in items:
        href = item.get("href")
        if href:
            full_link = BASE_URL + "/" + href
            links.append(full_link)

    return links