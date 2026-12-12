from demo_inventory.inventory import Item, low_stock, normalize_name, totals_by_category

ITEMS = [Item("b", "x", 2), Item("a", "x", 3), Item("c", "y", 50)]


def test_totals_by_category() -> None:
    assert totals_by_category(ITEMS) == {"x": 5, "y": 50}


def test_totals_by_category_empty() -> None:
    assert totals_by_category([]) == {}


def test_low_stock_sorted_by_name() -> None:
    assert [i.name for i in low_stock(ITEMS, 10)] == ["a", "b"]


def test_low_stock_excludes_threshold() -> None:
    assert low_stock(ITEMS, 2) == []


def test_normalize_name() -> None:
    assert normalize_name("  Hex   BOLT ") == "hex bolt"
