# === Stage 23: Аномальные значения ===
# Project: SpiceRack
import statistics
from collections import Counter


def detect_anomalies(species_rows, threshold_multiplier=3.0):
    numeric_fields = []
    for field_name in ("shelf_life_days", "quantity_per_serving", "storage_cost"):
        values = []
        for row in species_rows:
            raw = row.get(field_name)
            if isinstance(raw, (int, float)):
                values.append(float(raw))
        if len(values) >= 2:
            numeric_fields.append((field_name, values))

    anomalies = []
    for field_name, values in numeric_fields:
        try:
            mean = statistics.mean(values)
            std_dev = statistics.pstdev(values)
        except statistics.StatisticsError:
            continue

        if std_dev == 0:
            continue

        lower_bound = mean - threshold_multiplier * std_dev
        upper_bound = mean + threshold_multiplier * std_dev

        for row in species_rows:
            raw = row.get(field_name)
            if isinstance(raw, (int, float)):
                value = float(raw)
                if value < lower_bound or value > upper_bound:
                    anomalies.append({
                        "field": field_name,
                        "value": value,
                        "species_name": row.get("name"),
                        "z_score": (value - mean) / std_dev,
                    })

    return anomalies


def summarize_anomalies(anomalies):
    if not anomalies:
        return "Аномальных значений не обнаружено."

    field_counts = Counter(a["field"] for a in anomalies)
    summary_lines = ["Обнаружено аномальных значений:"]
    for field, count in field_counts.most_common():
        summary_lines.append(f"  {field}: {count}")
    return "\n".join(summary_lines)
