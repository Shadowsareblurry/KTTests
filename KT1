"""KT1: студенческий дизайн-тесты для Gilded Rose (13 тестов).

Ожидания записаны по ПРАВИЛАМ ката, поэтому тесты на дефект D1
(Conjured Mana Cake) падают: фактическое поведение — деградация
как у обычного товара.
"""

from gilded_rose import Item, GildedRose


def update(*items):
    GildedRose(list(items)).update_quality()
    return items


def test_normal_before_deadline():
    item, = update(Item("Normal Item", 5, 20))
    assert item.sell_in == 4
    assert item.quality == 19


def test_normal_after_deadline():
    item, = update(Item("Normal Item", 0, 20))
    assert item.sell_in == -1
    assert item.quality == 18


def test_normal_quality_not_negative():
    item, = update(Item("Normal Item", 5, 0))
    assert item.sell_in == 4
    assert item.quality == 0


def test_aged_brie_increases():
    item, = update(Item("Aged Brie", 5, 20))
    assert item.sell_in == 4
    assert item.quality == 21


def test_aged_brie_after_deadline():
    item, = update(Item("Aged Brie", 0, 20))
    assert item.sell_in == -1
    assert item.quality == 22


def test_aged_brie_max_50():
    item, = update(Item("Aged Brie", 5, 50))
    assert item.sell_in == 4
    assert item.quality == 50


def test_sulfuras_unchanged():
    item, = update(Item("Sulfuras, Hand of Ragnaros", 0, 80))
    assert item.sell_in == 0
    assert item.quality == 80


def test_backstage_long():
    item, = update(Item("Backstage passes to a TAFKAL80ETC concert", 15, 20))
    assert item.sell_in == 14
    assert item.quality == 21


def test_backstage_medium():
    item, = update(Item("Backstage passes to a TAFKAL80ETC concert", 10, 20))
    assert item.sell_in == 9
    assert item.quality == 22


def test_backstage_short():
    item, = update(Item("Backstage passes to a TAFKAL80ETC concert", 5, 20))
    assert item.sell_in == 4
    assert item.quality == 23


def test_backstage_after_concert():
    item, = update(Item("Backstage passes to a TAFKAL80ETC concert", 0, 20))
    assert item.sell_in == -1
    assert item.quality == 0


def test_conjured_before_deadline():
    item, = update(Item("Conjured Mana Cake", 3, 10))
    assert item.sell_in == 2
    assert item.quality == 8


def test_conjured_after_deadline():
    item, = update(Item("Conjured Mana Cake", 0, 10))
    assert item.sell_in == -1
    assert item.quality == 6
