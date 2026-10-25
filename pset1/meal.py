def main():
    time = input("what time is it? ")
    float_time = convert(time)
    if 7 <= float_time <= 8:
        print("breakfast time")
    elif 12 <= float_time <= 13:
        print("lunch time")
    elif 18 <= float_time <= 19:
        print("dinner time")
    else:
        return

def convert(time):
    hours, minutes = time.split(":")
    time_in_float = float(hours) + (float(minutes) / 60)
    return time_in_float

if __name__ == "__main__":
    main()
