import datetime as dt

"""Импортируем модуль datetime."""

from decimal import Decimal

DATE_FORMAT = "%Y-%m-%d"

goods = {}


def add(items, title, amount, expiration_date=None):
    """Добавляет продукт в холодильник."""
    if title not in items:
        items[title] = []

    if expiration_date is not None:
        expiration_date = dt.datetime.strptime(
            expiration_date,
            DATE_FORMAT,
        ).date()
    items[title].append(
        {
            "amount": Decimal(amount),
            "expiration_date": expiration_date})



def add_by_note(items, note):
    """Выполняет проверку срока годности."""
    parts = note.split()
    try:
        dt.datetime.strptime(parts[-1], DATE_FORMAT)
        expiration_date = parts[-1]
        amount = parts[-2]
        title = " ".join(parts[:-2])
    except ValueError:
        expiration_date = None
        amount = parts[-1]
        title = " ".join(parts[:-1])

    add(items, title, amount, expiration_date)


def find(items, needle):
    """Перебор ключей без учета регистра."""
    result = []

    for title in items:
        if needle.lower() in title.lower():
            result.append(title)

    return result


def get_amount(items, needle):
    """Выполняет сумму товаров в холодильнике."""
    product_amount = Decimal("0")

    for title in find(items, needle):
        for part in items[title]:
            product_amount += part["amount"]

    return product_amount


def get_expired(items, in_advance_days=0):
    """Контроль срока годности."""
    result = []
    today = dt.date.today()
    check_date = today + dt.timedelta(days=in_advance_days)

    for title, parts in items.items():
        amount = Decimal("0")

        for part in parts:
            expiration_date = part["expiration_date"]

            if expiration_date is not None and expiration_date <= check_date:
                amount += part["amount"]

        if amount > 0:
            result.append((title, amount))

    return result


add_by_note(goods, "Молоко 2 2026-05-30")
add_by_note(goods, "Вода 1.5")
add_by_note(goods, "Пельмени Универсальные 0.5 2023-07-15")
add_by_note(goods, "Пельмени Универсальные 2 2023-08-01")

print(goods)
print(find(goods, "мол"))
print(get_amount(goods, "Пельмени"))
print(get_expired(goods))
