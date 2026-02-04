import requests
from app.config.mapbox import MAPBOX_TOKEN

def get_distance_duration(pickup, drop):
    url = (
        f"https://api.mapbox.com/directions/v5/mapbox/driving/"
        f"{pickup[1]},{pickup[0]};{drop[1]},{drop[0]}"
    )

    params = {
        "access_token": MAPBOX_TOKEN,
        "geometries": "geojson"
    }

    response = requests.get(url, params=params)
    data = response.json()

    route = data["routes"][0]

    return {
        "distance_km": route["distance"] / 1000,
        "duration_min": route["duration"] / 60,
    }


def autocomplete(query: str):
    pass

def geocode(address: str):
    pass

def reverse_geocode(lat: float, lng: float):
    pass

def distance_matrix(origins, destinations):
    pass
