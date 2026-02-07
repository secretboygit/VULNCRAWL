from crawler.crawler import crawl_site
from reporter.terminal_report import banner

banner()
target = input("Enter target URL: ").strip()
crawl_site(target)
