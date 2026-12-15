# === Stage 18: Избранное ===
# Project: SpiceRack
import uuid


class Favorite:
    """Пометка избранного для записи о специи."""

    def __init__(self, name):
        self.id = uuid.uuid4().hex
        self.name = name
        self.marked = False

    def toggle(self):
        self.marked = not self.marked

    def is_marked(self):
        return self.marked

    def reset(self):
        self.marked = False


class SpiceFavorites:
    """Управление списком избранных специй для каталога."""

    def __init__(self):
        self._favorites = {}

    def add_favorite(self, spice_name):
        favorite = self._favorites.get(spice_name)
        if favorite is None:
            favorite = Favorite(spice_name)
            self._favorites[spice_name] = favorite
        favorite.toggle()
        return favorite

    def remove_favorite(self, spice_name):
        favorite = self._favorites.pop(spice_name, None)
        if favorite is not None:
            favorite.reset()
        return favorite

    def is_favorited(self, spice_name):
        return spice_name in self._favorites

    def get_favorite(self, spice_name):
        return self._favorites.get(spice_name)

    def list_favorites(self):
        return [name for name, favorite in self._favorites.items() if favorite.is_marked()]
