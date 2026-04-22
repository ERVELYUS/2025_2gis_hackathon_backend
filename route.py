import json
import requests

headers = {
    "Content-Type": "application/json",
}

# API
params = {"key": "b7303a8b-1d9a-4a04-8a8c-16f6386977f6"}

json_data = {
    "points": [
        {
            "type": "stop",
            "lon": 37.582591,
            "lat": 55.775364,
        },
        {
            "type": "stop",
            "lon": 37.579206,
            "lat": 55.774362,
        },
    ],
    "locale": "ru",
    "transport": "driving",
    "route_mode": "fastest",
    "traffic_mode": "jam",
}

zip_response = requests.post(
    "http://routing.api.2gis.com/routing/7.0.0/global",
    params=params,
    headers=headers,
    json=json_data,
)

response = json.loads(zip_response.text)

print(response["result"])
