import re


def extract_course_objectives(text):
    """
    Extract course objectives.
    """

    objectives = []

    pattern = re.search(
        r"COURSE OBJECTIVES:(.*?)UNIT",
        text,
        re.DOTALL | re.IGNORECASE
    )

    if pattern:

        block = pattern.group(1)

        lines = block.split("\n")

        for line in lines:

            line = line.strip()

            if len(line) < 5:
                continue

            line = re.sub(r"^[oO•.\-\d]+\s*", "", line)

            objectives.append(line)

    return objectives