# === Stage 16: Слияние записей ===
# Project: SpiceRack
import random


def merge_record(primary, secondary, strategy):
    """
    Объединяет две записи «специя» полей: название, происхождение, форма, срок годности.
    Для каждого поля выбирается победитель по переданной стратегии.
    Стратегии: 'first', 'second', 'primary_nonempty', 'secondary_nonempty', 'longer_shelf', 'shorter_shelf'.
    """
    fields = ('название', 'происхождение', 'форма', 'срок годности')
    result = {}
    for field in fields:
        primary_value = primary.get(field)
        secondary_value = secondary.get(field)
        if strategy == 'first':
            result[field] = primary_value
        elif strategy == 'second':
            result[field] = secondary_value
        elif strategy == 'primary_nonempty':
            result[field] = primary_value if primary_value else secondary_value
        elif strategy == 'secondary_nonempty':
            result[field] = secondary_value if secondary_value else primary_value
        elif strategy == 'longer_shelf':
            result[field] = primary_value if primary_value >= secondary_value else secondary_value
        elif strategy == 'shorter_shelf':
            result[field] = primary_value if primary_value <= secondary_value else secondary_value
        else:
            raise ValueError(f'Неизвестная стратегия: {strategy}')
    return result


def random_winner(primary, secondary):
    """
    Случайным образом выбирает победителя для каждого поля из двух записей.
    """
    fields = ('название', 'происхождение', 'форма', 'срок годности')
    result = {}
    for field in fields:
        result[field] = random.choice([primary.get(field), secondary.get(field)])
    return result


if __name__ == '__main__':
    first = {'название': 'Карри', 'происхождение': 'Индия', 'форма': 'порошок', 'срок годности': 12}
    second = {'название': 'Куркума', 'происхождение': 'Индия', 'форма': 'палочки', 'срок годности': 24}
    print(merge_record(first, second, 'longer_shelf'))
    print(merge_record(first, second, 'shorter_shelf'))
    print(merge_record(first, second, 'primary_nonempty'))
    print(random_winner(first, second))
