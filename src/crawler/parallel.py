from concurrent.futures import ThreadPoolExecutor, as_completed

def crawl_links_parallel(links, crawl_func, max_workers=5):
    results = []

    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = [executor.submit(crawl_func, link) for link in links]

        for future in as_completed(futures):
            try:
                results.append(future.result())
            except:
                pass

    return results