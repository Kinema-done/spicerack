# === Stage 20: История изменений ===
# Project: SpiceRack
from datetime import datetime


class SpiceChange:
    def __init__(self, field, value):
        self.field = field
        self.value = value
        self.changed_at = datetime.now().isoformat(timespec="seconds")

    def __repr__(self):
        return f"SpiceChange({self.field}={self.value!r}, {self.changed_at})"

    def to_dict(self):
        return {"field": self.field, "value": self.value, "changed_at": self.changed_at}


class Spice:
    def __init__(self, name, origin, form, shelf_life):
        self.name = name
        self.origin = origin
        self.form = form
        self.shelf_life = shelf_life
        self.change_log = []

    def update_field(self, field, value):
        if field not in self._valid_fields():
            raise ValueError(f"Недопустимое поле для изменения: {field}")
        self.change_log.append(SpiceChange(field, value))
        setattr(self, field, value)

    def _valid_fields(self):
        return {"name", "origin", "form", "shelf_life"}

    def get_history(self):
        return list(self.change_log)

    def __repr__(self):
        return (
            f"Spice(name={self.name!r}, origin={self.origin!r}, "
            f"form={self.form!r}, shelf_life={self.shelf_life!r})"
        )


class SpiceCatalog:
    def __init__(self):
        self.spices = []

    def add_spice(self, spice):
        if not isinstance(spice, Spice):
            raise TypeError("Добавляемый объект должен быть экземпляром Spice")
        self.spices.append(spice)
        return spice

    def find_by_name(self, name):
        for spice in self.spices:
            if spice.name == name:
                return spice
        return None

    def all_changes(self):
        history = []
        for spice in self.spices:
            history.extend(spice.get_history())
        return history

    def __repr__(self):
        return f"SpiceCatalog(spices={self.spices}, changes={self.all_changes()})"


if __name__ == "__main__":
    catalog = SpiceCatalog()
    cumin = Spice(
        name="Куркума",
        origin="Индия",
        form="порошок",
        shelf_life="2 года",
    )
    catalog.add_spice(cumin)
    cumin.update_field("shelf_life", "3 года")
    cumin.update_field("origin", "Вьетнам")
    print(cumin)
    print(cumin.get_history())
    print(catalog.all_changes())
