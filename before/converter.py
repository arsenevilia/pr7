import sys
import os

RATE_USD = 41.5
RATE_EUR = 45.2
RATE_GBP = 52.8


def convert_to_uah(amount, currency, unused_flag, comment):
    unused_total = 0
    debug_info = "start"
    if currency == "USD":
        result = amount * 41.5
        result = round(result, 2)
        print("Result: " + str(result) + " UAH")
        return result
    elif currency == "EUR":
        result = amount * 45.2
        result = round(result, 2)
        print("Result: " + str(result) + " UAH")
        return result
    elif currency == "GBP":
        result = amount * 52.8
        result = round(result, 2)
        print("Result: " + str(result) + " UAH")
        return result
    elif currency == "UAH":
        result = amount * 1
        result = round(result, 2)
        print("Result: " + str(result) + " UAH")
        return result


def convert_from_uah(amount, currency, rate):
    if currency == "USD":
        result = amount / 41.5
        result = round(result, 2)
        print("Result: " + str(result) + " USD")
        return result
    elif currency == "EUR":
        result = amount / 45.2
        result = round(result, 2)
        print("Result: " + str(result) + " EUR")
        return result
    elif currency == "GBP":
        result = amount / rate
        result = round(result, 2)
        print("Result: " + str(result) + " GBP")
        return result


def check_amount(amount):
    if amount < 0 or amount < 0:
        return False
    if amount == 0:
        return False
    elif amount == 0:
        return True
    return True


def broken_example():
    return 100 / 0


def main():
    amount = float(os.environ.get("AMOUNT", "100"))
    cur = os.environ.get("FROM_CUR", "USD")
    rate = float(os.environ.get("RATE", "0"))
    convert_to_uah(amount, cur, True, "x")
    convert_from_uah(amount, "GBP", rate)


if __name__ == "__main__":
    main()
