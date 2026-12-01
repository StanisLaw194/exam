FULL_NAME = "Люлько Станіслав Сергійович"

RATES = {
    "1": 0.05,
    "2": 0.10,
    "3": 0.15,
}


def calculate_duty(import_amount, group):
    amount = float(import_amount)

    if amount < 0:
        raise ValueError("Сума імпорту не може бути від’ємною.")

    if group not in RATES:
        raise ValueError("Невідома група товарів.")

    return round(amount * RATES[group], 2)


def main():
    print(FULL_NAME)
    print("Група 1 — 5 %, група 2 — 10 %, група 3 — 15 %")

    try:
        amount = input("Введіть суму імпорту: ")
        group = input("Введіть групу товарів: ").strip()

        result = calculate_duty(amount, group)
        print(f"Сума мита***: {result:.2f}")

    except ValueError as error:
        print(f"Помилка: {error}")


if __name__ == "__main__":
    main()