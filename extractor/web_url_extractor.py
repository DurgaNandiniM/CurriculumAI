import re
from utils.section_parser import extract_section


def extract_web_urls(text):
    """
    Extract Web URLs from syllabus.
    """

    urls = []

    section = extract_section(
        text,
        "WEB URLs:",
        "COURSE ARTICULATION MATRIX"
    )

    if not section:
        return urls

    # Find all URLs
    found_urls = re.findall(r"https?://[^\s]+", section)

    for url in found_urls:
        urls.append(url.strip())

    return urls