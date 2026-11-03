def main():
    distances = {
        "Voyager 1": 163,
        "Voyager 2": 136,
        "Pioneer 10": 80,
        "New Horizons": 58,
        "Pioneer 11": 44
    }

    for distance in distances.values():
        print(f"{distance} AU is {convert(distance)} in meters.")


def convert(au):
    meters = au * 149597870700
    return meters

main()
