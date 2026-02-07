from utils.helpers import get_parameters
from reporter.terminal_report import alert

SQLI_KEYWORDS = [
    "sql", "syntax", "mysql", "query failed", "warning"
]

def check_sqli(url, response):
    params = get_parameters(url)

    if not params:
        return

    body = response.text.lower()

    for keyword in SQLI_KEYWORDS:
        if keyword in body:
            alert(
                "HIGH",
                "SQL Injection (Possible)",
                url,
                "Database error keyword detected in response"
            )
            break
