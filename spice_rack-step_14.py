# === Stage 14: Быстрые фильтры ===
# Project: SpiceRack
import datetime

TODAY = datetime.date.today()


def parse_expiry(value):
    if not value:
        return None
    text = str(value).strip()
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%m/%d/%Y", "%Y/%m/%d", "%d-%m-%Y"):
        try:
            return datetime.date.fromformat(text, fmt)
        except ValueError:
            continue
    try:
        return datetime.datetime.fromisoformat(text).date()
    except ValueError:
        return None


def filter_spices(spices, kind):
    result = []
    for spice in spices:
        expiry = parse_expiry(getattr(spice, "expiry", None))
        if expiry is None:
            continue
        if kind == "today" and expiry == TODAY:
            result.append(spice)
        elif kind == "week" and expiry >= TODAY and expiry <= TODAY + datetime.timedelta(days=7):
            result.append(spice)
        elif kind == "expired" and expiry < TODAY:
            result.append(spice)
    return result


def get_spices_by_expiry(spices, kind):
    return filter_spices(spices, kind)
