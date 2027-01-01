# === Stage 24: Рецепт смеси ===
# Project: SpiceRack
def calculate_mixture_ratio(mixture_name, mixture, total_weight):
    """Рассчитывает пропорции ингредиентов смеси для заданного общего веса."""
    if not mixture or not isinstance(mixture, dict):
        raise ValueError("Смесь не указана")
    if total_weight <= 0:
        raise ValueError("Вес должен быть положительным")

    ingredients = mixture.get("ingredients", {})
    if not ingredients:
        raise ValueError("Смесь не содержит ингредиентов")

    ratios = {}
    total_fraction = 0

    for ingredient_name, fraction in ingredients.items():
        if fraction < 0:
            raise ValueError(f"Дробь ингредиента '{ingredient_name}' отрицательна")
        ratios[ingredient_name] = 0.0
        total_fraction += fraction

    if total_fraction == 0:
        raise ValueError("Сумма долей ингредиентов равна нулю")

    for ingredient_name in ratios:
        ratios[ingredient_name] = round((ratios[ingredient_name] / total_fraction) * total_weight, 2)

    return ratios


def calculate_mixture(mixture_name, mixture, total_weight):
    """Рассчитывает состав смеси с нормализацией долей и выводом результата."""
    ratios = calculate_mixture_ratio(mixture_name, mixture, total_weight)
    total = sum(ratios.values())

    print(f"Смесь '{mixture_name}' на вес {total_weight} г:")
    for ingredient_name, amount in ratios.items():
        print(f"  {ingredient_name}: {amount} г")

    return ratios


if __name__ == "__main__":
    sample_mixture = {
        "name": "Хмуссини",
        "ingredients": {"зира": 0.4, "куркума": 0.3, "чили": 0.3},
    }

    print("Расчёт пропорций хмуссини для 100 г:")
    calculate_mixture(sample_mixture["name"], sample_mixture, 100)

    print("\nРасчёт пропорций хмуссини для 350 г:")
    calculate_mixture(sample_mixture["name"], sample_mixture, 350)
