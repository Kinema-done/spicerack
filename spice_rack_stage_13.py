# === Stage 13: Постраничный вывод ===
# Project: SpiceRack
from typing import List, Optional

PAGE_SIZE_DEFAULT = 20
MAX_PAGE_SIZE = 100


class SpiceNotFoundError(Exception):
    pass


def parse_page_size(value: Optional[str]) -> int:
    if value is None:
        return PAGE_SIZE_DEFAULT
    try:
        size = int(value)
    except (TypeError, ValueError):
        return PAGE_SIZE_DEFAULT
    return max(1, min(size, MAX_PAGE_SIZE))


def parse_page_number(value: Optional[str]) -> int:
    if value is None:
        return 1
    try:
        page = int(value)
    except (TypeError, ValueError):
        return 1
    return max(1, page)


class SpiceListPager:
    def __init__(self, spices: List[dict]):
        self._spices = spices

    def __iter__(self):
        return iter(self._spices)

    def __len__(self):
        return len(self._spices)


def paginate(spices: List[dict], page: int, page_size: int) -> dict:
    if page_size <= 0:
        page_size = PAGE_SIZE_DEFAULT
    start = (page - 1) * page_size
    end = start + page_size
    page_spices = spices[start:end]
    total = len(spices)
    total_pages = (total + page_size - 1) // page_size if page_size else 1
    return {
        "spices": page_spices,
        "page": page,
        "page_size": page_size,
        "total": total,
        "total_pages": total_pages,
        "has_next": end < total,
        "has_prev": page > 1,
        "next_page": page + 1 if end < total else None,
        "prev_page": page - 1 if page > 1 else None,
    }


def build_pagination_links(
    result: dict,
    base_url: str,
) -> List[str]:
    links = []
    page = result["page"]
    page_size = result["page_size"]
    if result["has_prev"]:
        links.append(f"{base_url}?page={page - 1}&size={page_size}")
    if result["has_next"]:
        links.append(f"{base_url}?page={page + 1}&size={page_size}")
    return links


def format_spice_page(result: dict) -> str:
    lines = []
    lines.append(f"Страница {result['page']} из {result['total_pages']}")
    lines.append(f"Записей: {result['total']}")
    lines.append(f"Показано: {len(result['spices'])}")
    if result["has_prev"]:
        lines.append(f"Предыдущая: /spices?page={result['prev_page']}&size={result['page_size']}")
    if result["has_next"]:
        lines.append(f"Следующая: /spices?page={result['next_page']}&size={result['page_size']}")
    return "\n".join(lines)


def fetch_spice_page(
    spices: List[dict],
    page_param: Optional[str] = None,
    size_param: Optional[str] = None,
) -> dict:
    page = parse_page_number(page_param)
    page_size = parse_page_size(size_param)
    result = paginate(spices, page, page_size)
    result["links"] = build_pagination_links(result, "/spices")
    result["summary"] = format_spice_page(result)
    return result
