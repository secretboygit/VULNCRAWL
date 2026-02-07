from utils.helpers import get_parameters
from reporter.terminal_report import alert

def check_reflected_xss(url, response):
    params = get_parameters(url)

    if not params:
        return

    body = response.text

    for param in params:
        if param in body:
            alert(
                "HIGH",
                "Reflected XSS (Possible)",
                url,
                f"Parameter '{param}' reflected in response without encoding"
            )
