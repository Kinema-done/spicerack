# === Stage 15: Поиск дубликатов ===
# Project: SpiceRack
import re
from typing import Dict, List, Tuple


def normalize_text(value: str) -> str:
    if value is None:
        return ""
    text = re.sub(r"\s+", " ", str(value)).strip()
    text = re.sub(r"[^a-zа-яё]", " ", text, flags=re.IGNORECASE)
    return re.sub(r"\s+", " ", text).lower()


def normalize_date(value) -> str:
    if value is None:
        return ""
    text = str(value)
    text = re.sub(r"[^0-9-]", "-", text)
    text = re.sub(r"-{2,}", "-", text)
    return text.strip("-")


def normalize_form(value) -> str:
    if value is None:
        return ""
    text = re.sub(r"\s+", " ", str(value)).strip()
    text = re.sub(r"\s*\(\s*.*?\s*\)\s*$", "", text).strip()
    text = re.sub(r"[^a-zа-яё]", " ", text, flags=re.IGNORECASE)
    return re.sub(r"\s+", " ", text).lower()


def normalize_origin(value) -> str:
    if value is None:
        return ""
    text = re.sub(r"\s+", " ", str(value)).strip()
    text = re.sub(r"[^a-zа-яё]", " ", text, flags=re.IGNORECASE)
    return re.sub(r"\s+", " ", text).lower()


def normalize_spice(value) -> Tuple[str, str, str, str]:
    return (
        normalize_text(getattr(value, "name", value.name)),
        normalize_origin(getattr(value, "origin", value.origin)),
        normalize_form(getattr(value, "form", value.form)),
        normalize_date(getattr(value, "shelf_life", value.shelf_life)),
    )


class DuplicateSpice:
    def __init__(self, index: int, signature: Tuple[str, str, str, str], record):
        self.index = index
        self.signature = signature
        self.record = record

    @property
    def name(self) -> str:
        return self.record.name if self.record is not None else self.signature[0]


def normalize_records(spices: List[dict]) -> Dict[Tuple[str, str, str, str], List[DuplicateSpice]]:
    groups: Dict[Tuple[str, str, str, str], List[DuplicateSpice]] = {}
    for index, record in enumerate(spices):
        signature = normalize_spice(record)
        groups.setdefault(signature, []).append(DuplicateSpice(index, signature, record))
    return groups


def find_duplicate_spices(spices: List[dict]) -> List[List[DuplicateSpice]]:
    duplicates = [
        group
        for group in normalize_records(spices).values()
        if len(group) > 1
    ]
    duplicates.sort(key=lambda group: group[0].name)
    return duplicates
