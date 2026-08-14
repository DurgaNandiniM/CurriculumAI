import re


def clean_text(text):
    """
    Clean extracted PDF text.
    """

    # Replace multiple spaces/tabs with a single space
    text = re.sub(r"[ \t]+", " ", text)

    # Replace multiple blank lines with one newline
    text = re.sub(r"\n+", "\n", text)

    # Remove strange unicode characters
    text = text.replace("\uf0b7", "")
    text = text.replace("\uf0a7", "")
    text = text.replace("\u2022", "")

    # Remove leading/trailing spaces
    text = text.strip()

    return text