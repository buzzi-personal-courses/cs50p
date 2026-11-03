def main():
    due = 50
    accumulated = 0

    while True:
        print(f"Amount Due: {due}")
        inserted = get_input()
        due -= inserted
        accumulated += inserted

        if accumulated >= 50:
            change = accumulated - 50
            print(f"Change Owed: {change}")
            break

def get_input():
    while True:
        n = int(input("Insert Coin: "))
        if n > 0:
            if n == 5 or n == 10 or n == 25:
                return n
            else:
                return 0 # explore why it was enough to just return 0 in case of failure, it has to do with the accumulation
main()
