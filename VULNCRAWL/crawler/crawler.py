import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from analyzer.response_analyzer import analyze_response

visited = set()

def crawl_site(url):
    if url in visited:
        return
    visited.add(url)

    try:
        response = requests.get(url, timeout=5)
    except:
        return

    print(f"[+] Crawling: {url}")

    content_type = response.headers.get("Content-Type", "")
    if "text/html" not in content_type:
        return

    analyze_response(url, response)

    soup = BeautifulSoup(response.text, "lxml")

    for link in soup.find_all("a", href=True):
        new_url = urljoin(url, link["href"])
        if urlparse(new_url).netloc == urlparse(url).netloc:
            crawl_site(new_url)
