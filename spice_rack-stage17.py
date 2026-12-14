# === Stage 17: Массовое обновление ===
# Project: SpiceRack
import copy


def preview_changes(species, predicate, updates):
    """
    Предварительный просмотр массового обновления «специя» по условию.

    species - список словарей с полями: название, происхождение, форма, срок годности.
    predicate - функция(специя) -> bool, отбирающая элементы для обновления.
    updates - список словарей обновлений вида {поле: новое_значение}.
    Возвращает список кортежей (индекс, перед, после) для отобранных элементов.
    """
    changes = []
    for index, item in enumerate(species):
        if predicate(item):
            before = copy.deepcopy(item)
            updated = copy.deepcopy(item)
            for field, value in updates.items():
                updated[field] = value
            changes.append((index, before, updated))
    return changes


def apply_changes(species, predicate, updates):
    """
    Массовое обновление выбранных «специя» по условию.

    Мутативно изменяет список species, применяя к отобранным элементам
    все поля из updates. Возвращает число применённых обновлений.
    """
    count = 0
    for index, item in enumerate(species):
        if predicate(item):
            for field, value in updates.items():
                item[field] = value
            count += 1
    return count


def select_by_origin(species, origin):
    """Отбор «специя» по происхождению для использования в условии."""
    return lambda item: item.get("происхождение") == origin


def select_by_form(species, form):
    """Отбор «специя» по форме для использования в условии."""
    return lambda item: item.get("форма") == form


def select_by_name_contains(species, substring):
    """Отбор «специя» по частичному совпадению названия для условия."""
    return lambda item: substring in item.get("название", "")


def select_by_expiry(species, max_days):
    """Отбор «специя» по дате производства для условия по сроку годности."""
    return lambda item: item.get("срок годности") <= max_days


def preview_update_example(species, predicate, updates):
    """Удобная обёртка: предпросмотр с подписями полей для вывода в консоль."""
    changes = preview_changes(species, predicate, updates)
    print(f"Найдено элементов для обновления: {len(changes)}")
    if changes:
        print("Предварительный просмотр изменений:")
        for index, before, after in changes:
            print(f"  [{index}] {before} -> {after}")
    return changes
