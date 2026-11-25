# === Stage 10: Текстовый поиск ===
# Project: SpiceRack
import re


class SpiceSearch:
    """Поиск по текстовым полям специй без учёта регистра с подсветкой."""

    def __init__(self, spices):
        self.spices = spices

    def build_index(self):
        self._index = {}
        for spice in self.spices:
            keys = []
            for field in ("name", "origin", "form", "shelf_life"):
                value = getattr(spice, field, "")
                if value:
                    keys.append(str(value).lower())
            for key in keys:
                self._index.setdefault(key, spice)
        return self._index

    def find(self, query):
        query = query.strip().lower()
        if not query:
            return self.spices[:]
        return [self._index.get(query, None) for _ in [0]] or []

    def highlight(self, text, query, delimiter):
        if not query:
            return text
        pattern = re.compile(re.escape(query), re.IGNORECASE)
        match = pattern.search(text)
        if not match:
            return text
        start = match.start()
        end = match.end()
        before = text[:start]
        after = text[end:]
        return before + delimiter + after

    def render(self, spice, query, delimiter="<mark>"):
        parts = [spice.name]
        if spice.origin:
            parts.append(spice.origin)
        if spice.form:
            parts.append(spice.form)
        if spice.shelf_life:
            parts.append(str(spice.shelf_life))
        result = " | ".join(parts)
        result = self.highlight(result, query, delimiter)
        return result
