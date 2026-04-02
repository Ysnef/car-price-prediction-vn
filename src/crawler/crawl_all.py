from crawler.crawl_list import get_links
from crawler.crawl_detail import crawl_detail
from crawler.parallel import crawl_links_parallel

import pandas as pd
import time
import random
import os


def crawl_pages(start_page=1, end_page=5):
    for page in range(start_page, end_page + 1):
        print(f"\n===== PAGE {page} =====")

        # ===== 1. Lấy links =====
        links = get_links(page)
        print(f"Found {len(links)} links")

        if len(links) == 0:
            print("No more data, stop.")
            break

        # ===== 2. Crawl parallel (GIẢM THREAD) =====
        data_batch = crawl_links_parallel(
            links,
            crawl_detail,
            max_workers=3   # 👈 giảm từ 5 → 3 để tránh block
        )

        print(f"Collected {len(data_batch)} items")

        # ===== 3. Lưu kiểu append (KHÔNG GHI ĐÈ) =====
        df = pd.DataFrame(data_batch)

        df.to_csv(
            "data_raw.csv",
            mode="a",
            header=not os.path.exists("data_raw.csv"),
            index=False
        )

        # ===== 4. Nghỉ giữa page (QUAN TRỌNG) =====
        sleep_time = random.uniform(1.5, 3)
        print(f"Sleeping {sleep_time:.2f}s...")
        time.sleep(sleep_time)

    print("\nDone crawling!")


if __name__ == "__main__":
    crawl_pages(800,1000)