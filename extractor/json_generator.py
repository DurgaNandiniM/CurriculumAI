import json


def generate_json(data):

    return json.dumps(
        data,
        indent=4,
        ensure_ascii=False
    )