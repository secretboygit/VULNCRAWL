from urllib.parse import urlparse, parse_qs

def get_parameters(url):
    parsed = urlparse(url)
    return parse_qs(parsed.query)
