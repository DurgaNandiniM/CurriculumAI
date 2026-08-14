import re


def extract_section(text, start_keyword, end_keyword=None):
    """
    Extract a section between two headings.
    """

    start_pattern = re.escape(start_keyword)

    if end_keyword:
        end_pattern = re.escape(end_keyword)
        pattern = rf"{start_pattern}(.*?){end_pattern}"
    else:
        pattern = rf"{start_pattern}(.*)"

    match = re.search(
        pattern,
        text,
        re.DOTALL | re.IGNORECASE
    )

    if not match:
        return ""

    section = match.group(1)

    # Remove excessive blank lines
    section = re.sub(r"\n\s*\n", "\n", section)

    # Remove leading/trailing whitespace
    section = section.strip()

    return section