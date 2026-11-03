WORDS = {
    "PAIR": 4,
    "HAIR": 4,
    "CHAIR": 5,
    "GRAPHIC": 7
    }

def main():
    print("Welcome to Spelling Bee!")

    for key_word, value_points in WORDS.items():
        print(f"{key_word} was worth {value_points}")


main()
