import re
from utils.section_parser import extract_section


def extract_reference_books(text):
    """
    Extract reference books from syllabus.
    """

    books = []

    # Extract only REFERENCE BOOKS section
    section = extract_section(
        text,
        "REFERENCE BOOKS:",
        "WEB URLs:"
    )

    if not section:
        return books

    lines = [line.strip() for line in section.split("\n") if line.strip()]

    current_book = ""

    for line in lines:

        # Detect new reference book
        if re.match(r"^[1-9]\.", line):

            if current_book:
                books.append(current_book.strip())

            current_book = line

        else:
            current_book += " " + line

    if current_book:
        books.append(current_book.strip())

    return books