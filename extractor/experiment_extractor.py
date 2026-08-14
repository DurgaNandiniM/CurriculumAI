import re


def extract_experiments(text):

    experiments = []

    match = re.search(
        r"LIST OF EXPERIMENTS :(.*?)LABORATORY",
        text,
        re.DOTALL | re.IGNORECASE
    )

    if match:

        lines = match.group(1).split("\n")

        for line in lines:

            line = line.strip()

            if re.match(r"^[0-9Il]+\.", line):
                experiments.append(line)

    return experiments