from reporter.terminal_report import alert
from checks.csrf import check_csrf
from checks.sqli import check_sqli
from checks.xss import check_reflected_xss

def analyze_response(url, response):

    headers = response.headers

    if "X-Frame-Options" not in headers:
        alert(
            "MEDIUM",
            "Security Misconfiguration",
            url,
            "X-Frame-Options header missing"
        )

    check_sqli(url, response)
    check_reflected_xss(url, response)
    check_csrf(url, response)
