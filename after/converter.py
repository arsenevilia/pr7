"""Конвертер валют (варіант 3): виправлена версія після аналізу SonarQube."""
import os

RATES_TO_UAH = {
    "USD": 41.5,
    "EUR": 45.2,
    "GBP": 52.8,
    "UAH": 1.0,
}


def get_rate(currency):
    """Повертає курс валюти до гривні або викликає помилку для невідомої валюти."""
    if currency not in RATES_TO_UAH:
        raise ValueError(f"Непідтримувана валюта: {currency}")
    return RATES_TO_UAH[currency]


def convert_to_uah(amount, currency):
    """Переводить суму з валюти currency у гривні."""
    return round(amount * get_rate(currency), 2)


def convert_from_uah(amount, currency):
    """Переводить суму з гривень у валюту currency (з перевіркою ділення на нуль)."""
    rate = get_rate(currency)
    if rate == 0:
        raise ZeroDivisionError("Курс не може дорівнювати нулю")
    return round(amount / rate, 2)


def main():
    amount = float(os.environ.get("AMOUNT", "100"))
    currency = os.environ.get("FROM_CUR", "USD")
    print(f"Result: {convert_to_uah(amount, currency)} UAH")
    print(f"Result: {convert_from_uah(amount, 'GBP')} GBP")


if __name__ == "__main__":
    main()
