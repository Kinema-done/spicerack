# === Stage 11: Теги ===
# Project: SpiceRack
from abc import ABC, abstractmethod


class SpiceTagError(ValueError):
    """Ошибка, связанная с тегами специй."""


class SpiceTag:
    """Тег, прикреплённый к специи.

    Хранит название тега и ссылку на специю.
    """

    def __init__(self, name, spice):
        if not name:
            raise SpiceTagError("Имя тега не может быть пустым")
        if spice is None:
            raise SpiceTagError("Тег не может ссылаться на отсутствующую специю")
        self.name = name
        self.spice = spice

    def __repr__(self):
        return f"SpiceTag(name={self.name!r}, spice={self.spice!r})"

    def __eq__(self, other):
        return isinstance(other, SpiceTag) and self.name == other.name \
            and self.spice is other.spice

    def __hash__(self):
        return hash((self.name, id(self.spice)))


class SpiceTagRegistry(ABC):
    """Регистр тегов для коллекций специй."""

    @abstractmethod
    def add_tag(self, spice, name):
        """Добавить тег к специи."""

    @abstractmethod
    def remove_tag(self, spice, name):
        """Удалить тег от специи."""

    @abstractmethod
    def find_by_tag(self, name):
        """Вернуть список специй с указанным тегом."""

    def _register(self, spice, name):
        if spice is None:
            raise SpiceTagError("Специя не может быть None")
        if not name:
            raise SpiceTagError("Имя тега не может быть пустым")
        return SpiceTag(name, spice)

    def _unregister(self, spice, tag):
        if spice is None or tag is None:
            return
        if spice not in tag.spice.__dict__.get("_tags", []):
            return
        if tag.name in spice._tags:
            spice._tags.remove(tag)

    def _collect(self, tags):
        result = []
        for tag in tags:
            if tag.spice not in result:
                result.append(tag.spice)
        return result


class InMemorySpiceTagRegistry(SpiceTagRegistry):
    """Простой в-память реестр тегов."""

    def __init__(self):
        self._tags = {}

    def add_tag(self, spice, name):
        if name in self._tags:
            raise SpiceTagError(f"Тег '{name}' уже существует")
        tag = self._register(spice, name)
        spice._tags = spice.__dict__.setdefault("_tags", [])
        spice._tags.append(tag)
        self._tags[name] = tag
        return tag

    def remove_tag(self, spice, name):
        tag = self._tags.pop(name, None)
        self._unregister(spice, tag)
        return tag

    def find_by_tag(self, name):
        return self._collect(self._tags.get(name, []))


def create_spice_tag_registry():
    """Создать экземпляр реестра тегов специй."""
    return InMemorySpiceTagRegistry()


if __name__ == "__main__":
    registry = create_spice_tag_registry()

    class Spice:
        def __init__(self, name):
            self.name = name
            self._tags = []

        def __repr__(self):
            return f"Spice({self.name!r}, tags={[t.name for t in self._tags]})"

    cumin = Spice("кумин")
    turmeric = Spice("куркума")

    registry.add_tag(cumin, "пряность")
    registry.add_tag(cumin, "восточная кухня")
    registry.add_tag(turmeric, "пряность")

    print("Теги кумина:", [t.name for t in cumin._tags])
    print("Специи с тегом 'пряность':",
          [s.name for s in registry.find_by_tag("пряность")])

    registry.remove_tag(cumin, "восточная кухня")
    print("Теги кумина после удаления:", [t.name for t in cumin._tags])
    print("Специи с тегом 'восточная кухня':",
          registry.find_by_tag("восточная кухня"))
