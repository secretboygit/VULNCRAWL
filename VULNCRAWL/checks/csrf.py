from bs4 import BeautifulSoup
from reporter.terminal_report import alert

def check_csrf(url, response):
    soup = BeautifulSoup(response.text, "lxml")

    forms = soup.find_all("form")
    for form in forms:
        method = form.get("method", "get").lower()

        if method == "post":
            tokens = form.find_all("input", {"type": "hidden"})
            csrf_found = False

            for token in tokens:
                name = token.get("name", "").lower()
                if "csrf" in name or "token" in name:
                    csrf_found = True

            if not csrf_found:
                alert(
                    "HIGH",
                    "CSRF Risk",
                    url,
                    "POST form without CSRF token"
                )


