import re


def clean_topic(topic):
    """
    Clean extracted topic.
    """

    topic = topic.strip()

    # Replace multiple spaces with one space
    topic = re.sub(r"\s+", " ", topic)

    # Remove leading/trailing dots, spaces and hyphens
    topic = topic.strip(" .-")

    return topic


def extract_units(text):
    """
    Extract Units with Title, Hours and Topics.
    """

    units = []

    pattern = re.compile(
        r"(UNIT\s*_?\s*[IVX]+)(.*?)(?=UNIT\s*_?\s*[IVX]+|LIST OF EXPERIMENTS|COURSE OUTCOMES)",
        re.DOTALL | re.IGNORECASE
    )

    matches = pattern.findall(text)

    for unit_name, content in matches:

        lines = [line.strip() for line in content.split("\n") if line.strip()]

        if not lines:
            continue

        # -------------------------
        # Unit Title
        # -------------------------

        title = lines[0]

        # -------------------------
        # Hours
        # -------------------------

        hours = None
        start = 1

        if len(lines) > 1 and lines[1].isdigit():
            hours = int(lines[1])
            start = 2

        # -------------------------
        # Remaining Paragraph
        # -------------------------

        paragraph = " ".join(lines[start:])

        # Remove unwanted signature block
        paragraph = re.split(
            r"HEAD OF THE DEPARTMENT|PRINCIPAL",
            paragraph,
            flags=re.IGNORECASE
        )[0]

        # Normalize spaces
        paragraph = re.sub(r"\s+", " ", paragraph)
        # Normalize topic separators
        paragraph = re.sub(r"(?<=[A-Za-z0-9])-\s+", " - ", paragraph)

        # -------------------------
        # Split Topics
        # -------------------------

        # Split only on " - "
        raw_topics = re.split(r"\s+-\s+", paragraph)

        topics = []

        for topic in raw_topics:

            topic = clean_topic(topic)

            if len(topic) > 2:
                topics.append(topic)

        # -------------------------
        # Normalize Unit Name
        # -------------------------

        unit_name = re.sub(r"_", " ", unit_name)
        unit_name = re.sub(r"\s+", " ", unit_name).strip()

        units.append({
            "unit_number": unit_name,
            "title": title,
            "hours": hours,
            "topics": topics
        })

    return units