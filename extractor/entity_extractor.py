import re


def extract_course_info(text):
    """
    Extract basic course information from curriculum text.
    """

    data = {
        "course_code": None,
        "course_title": None,
        "prerequisite": None,
        "ltpslc": None,
        "theory_hours": None,
        "lab_hours": None,
        "contact_hours": None,
        "self_learning": None,
        "total_hours": None
    }

    lines = [line.strip() for line in text.split("\n") if line.strip()]

    # -----------------------------
    # Course Code
    # -----------------------------
    for line in lines:
        if re.fullmatch(r"[0-9]{2}[A-Z]{3}[0-9]{3}", line):
            data["course_code"] = line
            break

    # -----------------------------
    # Course Title
    # -----------------------------
    if data["course_code"]:

        index = lines.index(data["course_code"])

        for i in range(index + 1, min(index + 5, len(lines))):

            line = lines[i]

            if line.isupper() and len(line) > 5:
                data["course_title"] = line
                break

    # -----------------------------
    # LTPSLC
    # -----------------------------
    for i in range(len(lines) - 1):

        if lines[i] == "LTPSLC":

            value = re.sub(r"\s+", "", lines[i + 1])

            if  value.isdigit():
                data["ltpslc"] = value

            break

    # -----------------------------
    # Prerequisite
    # -----------------------------
    match = re.search(
        r"PREREQUISITE\s*:\s*(.*)",
        text,
        re.IGNORECASE
    )

    if match:
        data["prerequisite"] = match.group(1).strip()

    # -----------------------------
    # Laboratory Hours
    # -----------------------------
    match = re.search(
        r"LABORATORY\s*:\s*(\d+)",
        text,
        re.IGNORECASE
    )

    if match:
        data["lab_hours"] = int(match.group(1))

    # -----------------------------
    # Contact Hours
    # -----------------------------
    match = re.search(
        r"CONTACT HOURS\s*:\s*(\d+)",
        text,
        re.IGNORECASE
    )

    if match:
        data["contact_hours"] = int(match.group(1))

    # -----------------------------
    # Self Learning
    # -----------------------------
    match = re.search(
        r"SELF LEARNING\s*:?\s*(\d+)",
        text,
        re.IGNORECASE
    )

    if match:
        data["self_learning"] = int(match.group(1))

    # -----------------------------
    # Total Hours
    # -----------------------------
    match = re.search(
        r"TOTAL\s*:?\s*(\d+)",
        text,
        re.IGNORECASE
    )

    if match:
        data["total_hours"] = int(match.group(1))

    return data