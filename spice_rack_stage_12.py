# === Stage 12: Группировка ===
# Project: SpiceRack
from collections import Counter


def group_by_origin(spices):
    return dict(Counter(spices["origin"] for spices in spices))


def count_by_origin(spices):
    return Counter(spices["origin"] for spices in spices)


def print_by_origin(spices):
    counter = count_by_origin(spices)
    for origin, amount in sorted(counter.items()):
        print(f"{origin}: {amount}")


if __name__ == "__main__":
    sample = [
        {"name": "Curry", "origin": "Индия"},
        {"name": "Cumin", "origin": "Индия"},
        {"name": "Cinnamon", "origin": "Китай"},
        {"name": "Paprika", "origin": "Венгрия"},
        {"name": "Cumin", "origin": "Индия"},
    ]
    print_by_origin(sample)
