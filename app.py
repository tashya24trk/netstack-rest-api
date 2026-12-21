"""Netstack route finder, enhanced from DEVASC Lab 4.9.2 (Graphhopper API).

The API key is read from the GRAPHHOPPER_KEY environment variable.
Never write the key in this file.
"""
import os

import requests

GEOCODE_URL = "https://graphhopper.com/api/1/geocode"
ROUTE_URL = "https://graphhopper.com/api/1/route"
PROFILES = ("car", "bike", "foot")
QUIT = ("q", "quit")
METERS_PER_MILE = 1609.34


def validate_location(text):
    """Return the cleaned location, or raise ValueError if it is invalid."""
    text = text.strip()
    if len(text) < 2 or not any(c.isalpha() for c in text):
        raise ValueError("Location must contain at least 2 characters, including letters.")
    return text


def format_distance(meters, unit):
    """Format a distance in meters as km (metric) or miles (imperial)."""
    if unit == "imperial":
        return f"{meters / METERS_PER_MILE:.2f} mi"
    return f"{meters / 1000:.2f} km"


def format_duration(milliseconds):
    """Format milliseconds as hh:mm:ss."""
    minutes, seconds = divmod(int(milliseconds / 1000), 60)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d}"


def fetch_json(url, params):
    """Send a GET request. Raise RuntimeError with a readable message."""
    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()
    except requests.Timeout:
        raise RuntimeError("The server took too long to respond.") from None
    except requests.ConnectionError:
        raise RuntimeError("Cannot connect. Check your internet connection.") from None
    except (requests.RequestException, ValueError):
        raise RuntimeError("Invalid response from the server.") from None
    if response.status_code != 200:
        message = data.get("message", "Unknown error")
        raise RuntimeError(f"API error {response.status_code}: {message}")
    return data


def geocode(place, key):
    """Convert a place name to "latitude,longitude"."""
    data = fetch_json(GEOCODE_URL, {"q": place, "limit": 1, "key": key})
    if not data["hits"]:
        raise RuntimeError(f"Location not found: {place}")
    point = data["hits"][0]["point"]
    return f"{point['lat']},{point['lng']}"


def get_route(origin, destination, profile, key):
    """Return the first route between two places."""
    points = [geocode(origin, key), geocode(destination, key)]
    data = fetch_json(ROUTE_URL, {"point": points, "profile": profile, "key": key})
    return data["paths"][0]


def build_table(path, unit):
    """Turn the route data into a text table."""
    lines = [
        f"Duration : {format_duration(path['time'])}",
        f"Distance : {format_distance(path['distance'], unit)}",
        "-" * 80,
        f"{'No':<4}{'Distance':<12}Direction",
        "-" * 80,
    ]
    for number, step in enumerate(path["instructions"], start=1):
        distance = format_distance(step["distance"], unit)
        lines.append(f"{number:<4}{distance:<12}{step['text']}")
    return "\n".join(lines)


def main():
    key = os.getenv("GRAPHHOPPER_KEY")
    if not key:
        print("Set the GRAPHHOPPER_KEY environment variable first.")
        return

    print("Netstack Route Finder (type q to quit)")
    while True:
        profile = input("\nProfile, car/bike/foot [car]: ").strip().lower() or "car"
        if profile in QUIT:
            break
        if profile not in PROFILES:
            print("Unknown profile. Using car.")
            profile = "car"
        origin = input("Starting location: ")
        if origin.strip().lower() in QUIT:
            break
        destination = input("Destination: ")
        if destination.strip().lower() in QUIT:
            break
        unit = input("Unit, metric/imperial [metric]: ").strip().lower()
        try:
            path = get_route(validate_location(origin), validate_location(destination), profile, key)
            print(build_table(path, unit))
        except (ValueError, RuntimeError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
