# === Stage 21: Просмотр истории ===
# Project: SpiceRack
def render_spice_history_entry(specie, style="compact") -> str:
    """Возвращает компактное представление записи «специя».

    style:
      - "compact"  -> одна строка, минимально информативная
      - "full"     -> многострочное развернутое представление
    """
    if style == "compact":
        shelf = specie.get("shelf_life")
        if shelf:
            origin = specie.get("origin")
            return f"{specie['name']} · {shelf} · {origin}"
        return specie["name"]

    origin = specie.get("origin")
    form = specie.get("form")
    shelf = specie.get("shelf_life")
    lines = [f"Специя: {specie['name']}", f"Происхождение: {origin}"]
    if form:
        lines.append(f"Форма: {form}")
    if shelf:
        lines.append(f"Срок годности: {shelf}")
    return "\n".join(lines)


def history_diff(old, new):
    """Формирует компактную строку с изменениями между двумя версиями.

    old/new — словари полей специи (название, происхождение, форма, срок).
    Показывает только изменённые поля: старое значение через «->» новое.
    """
    changed = []
    for key in ("name", "origin", "form", "shelf_life"):
        if old.get(key) != new.get(key):
            changed.append(f"{key}: {old.get(key)} -> {new.get(key)}")
    if changed:
        return "Изменено: " + "; ".join(changed)
    return "без изменений"


class SpiceHistoryView:
    def __init__(self, record):
        self.record = record

    def render(self, style="compact"):
        return render_spice_history_entry(self.record, style=style)

    def render_changes(self, previous):
        return history_diff(previous, self.record)


def format_spice_history(specie, previous=None, style="compact"):
    if previous is not None:
        return SpiceHistoryView(specie).render_changes(previous)
    return SpiceHistoryView(specie).render(style=style)
