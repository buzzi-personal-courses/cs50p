def main():
    dollars = dollars_to_float(input("How much was the meal? "))
    percent = percent_to_float(input("What percentage would you like to tip? "))
    tip = dollars * percent
    print(f"Leave ${tip:.2f}")


def dollars_to_float(d):
    stripped_dollars = d.removeprefix("$")
    return float(stripped_dollars) / 100


def percent_to_float(p):
    stripped_percent = p.removesuffix("%")
    return float(stripped_percent)

main()

