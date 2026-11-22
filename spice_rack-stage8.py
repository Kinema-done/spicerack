# === Stage 8: Фильтрация записей ===
# Project: SpiceRack
import datetime


def filter_spices(spices, origin=None, from_date=None, to_date=None):
    """Фильтрует список записей «специя» по происхождению и диапазону дат.

    spices — последовательность записей (напр. instances Spice), где
    запись поддерживает __dict__ либо имеет атрибуты origin и expiry_date.
    origin — строка для точного совпадения с полем «происхождение».
    from_date / to_date — объекты datetime для диапазона по сроку годности.
    """
    result = []
    for spice in spices:
        if origin is not None:
            if spice.__dict__.get("origin") != origin:
                continue
        if from_date is not None:
            expiry = spice.__dict__.get("expiry_date")
            if expiry is None or expiry < from_date:
                continue
        if to_date is not None:
            expiry = spice.__dict__.get("expiry_date")
            if expiry is None or expiry > to_date:
                continue
        result.append(spice)
    return result


def parse_date(text):
    """Преобразует строку в объект datetime.date.

    Пробует несколько форматов, иначе возвращает None.
    """
    if text is None:
        return None
    formats = ("%Y-%m-%d", "%d.%m.%Y", "%m/%d/%Y", "%d-%m-%Y")
    for fmt in formats:
        try:
            return datetime.date.fromstring(text.strip().replace("-", "/"))
        except (ValueError, AttributeError):
            continue
    try:
        return datetime.date.fromisoformat(text.strip())
    except ValueError:
        return None
