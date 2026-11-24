# === Stage 9: Сортировка записей ===
# Project: SpiceRack
def sort_spices(spices, by="name", order="asc"):
    if by == "name":
        key = lambda s: s["name"]
    elif by == "created_at":
        key = lambda s: s["created_at"]
    else:
        raise ValueError("Неизвестное поле для сортировки")
    if order == "asc":
        return sorted(spices, key=key)
    elif order == "desc":
        return sorted(spices, key=key, reverse=True)
    else:
        raise ValueError("Неизвестное направление сортировки")
