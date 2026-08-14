import re
from utils.section_parser import extract_section


def normalize_code(code):
    """
    Normalize OCR mistakes in Course Outcome codes.
    """

    code = code.upper().replace(":", "").strip()

    replacements = {
        "COL": "CO1",
        "COI": "CO1",
        "CO1": "CO1",

        "COZ": "CO2",

        "COS": "CO5"
    }

    return replacements.get(code, code)


def extract_course_outcomes(text):
    """
    Extract Course Outcomes from the syllabus.
    """

    outcomes = []

    # Extract only the COURSE OUTCOMES section
    outcome_section = extract_section(
        text,
        "COURSE OUTCOMES:",
        "TEXT BOOK:"
    )

    if not outcome_section:
        return outcomes

    # Clean lines
    lines = [
        line.strip()
        for line in outcome_section.split("\n")
        if line.strip()
    ]

    i = 0

    while i < len(lines):

        line = lines[i]

        # Detect CO line
        match = re.match(r"^(CO[0-9ILSZ])\s*:?\s*(.*)", line, re.IGNORECASE)

        if match:

            code = normalize_code(match.group(1))
            description = match.group(2).strip()

            level = ""

            # Description may continue on next line
            if description == "" and i + 1 < len(lines):
                i += 1
                description = lines[i]

            # Look for Bloom's level
            k_match = re.search(r"(K[1-6])", description)

            if k_match:
                level = k_match.group(1)
                description = description.replace(level, "").strip()

            elif i + 1 < len(lines):

                k_match = re.search(r"(K[1-6])", lines[i + 1])

                if k_match:
                    level = k_match.group(1)
                    i += 1

            outcomes.append({
                "code": code,
                "description": description,
                "level": level
            })

        i += 1

    return outcomes