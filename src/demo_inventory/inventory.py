"""Pure inventory helpers."""

from collections import defaultdict
from dataclasses import dataclass


@dataclass(frozen=True)
class Item:
    name: str
    category: str
    quantity: int


def totals_by_category(items: list[Item]) -> dict[str, int]:
    totals: dict[str, int] = defaultdict(int)
    for item in items:
        totals[item.category] += item.quantity
    return dict(totals)


def low_stock(items: list[Item], threshold: int) -> list[Item]:
    return sorted((i for i in items if i.quantity < threshold), key=lambda i: i.name)


def normalize_name(name: str) -> str:
    return " ".join(name.split()).lower()
