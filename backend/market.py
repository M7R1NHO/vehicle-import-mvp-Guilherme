import json
from pathlib import Path


def get_spanish_market():
    file_path = Path(__file__).parent.parent / "data" / "spanish_market.json"

    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def find_similar_vehicles(vehicle):
    market = get_spanish_market()

    similar = []

    for car in market:

        if car["brand"].lower() != vehicle.brand.lower():
            continue

        if car["model"].lower() != vehicle.model.lower():
            continue

        if abs(car["year"] - vehicle.year) > 2:
            continue

        similar.append(car)

    return similar


def calculate_market_statistics(vehicles):
    if not vehicles:
        return {
            "count": 0,
            "average_price": 0,
            "minimum_price": 0,
            "maximum_price": 0
        }

    prices = [car["price"] for car in vehicles]

    return {
            "count": len(prices),
            "average_price": round(sum(prices) / len(prices), 2),
            "minimum_price": min(prices),
            "maximum_price": max(prices)
    }