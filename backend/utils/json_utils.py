import json


def clean_response(response):

    response = response.replace("```json", "")
    response = response.replace("```", "")

    return response.strip()


def parse_json(response):

    response = clean_response(response)

    return json.loads(response)