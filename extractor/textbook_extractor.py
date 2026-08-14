import re
from utils.section_parser import extract_section


def extract_textbooks(text):
    """
    Extract textbooks from syllabus.
    """

    books = []

    # Extract only TEXT BOOK section
    section = extract_section(
        text,
        "TEXT BOOK:",
        "REFERENCE BOOKS:"
    )

    if not section:
        return books

    lines = [line.strip() for line in section.split("\n") if line.strip()]

    current_book = ""

    for line in lines:

        # Detect start of a new book
        if re.match(r"^[123456789]\.", line):

            if current_book:
                books.append(current_book.strip())

            current_book = line

        else:
            current_book += " " + line

    if current_book:
        books.append(current_book.strip())

    return books