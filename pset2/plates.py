def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def is_valid(plate):
    #check n2 — length: max of 6 chars, min of 2 chars.
    if len(plate) > 6 or len(plate) < 2:
        return False

    # check n1 — must start with 2 letters.
    if plate[:2].isnumeric():
        return False

    # check n3 — numbers never in the middle, aka never followed by letters
    for char in plate:
        if char.isnumeric():
            break
    else:
        return True

# TODO: i check if there is a number, then act. what if there's NO numbers? it currently isn't handled.

    first_num = char
    if first_num == "0":
        return False
    position = plate.index(first_num)
    post_num = plate[position:]
    if not post_num.isnumeric():
        return False

    #check n5 — no punctuation (periods, spaces, or other marks)
    if not plate.isalnum():
        return False

    else:
        return True

main()
