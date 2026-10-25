def main():
    greeting = input("greeting: ")
    greeting_check(greeting)


def greeting_check(greeting):
    if greeting.lower() == "hello":
        print("$0.")
    elif "hello" in greeting or "Hello" in greeting:
        print("$0.")
    elif greeting.startswith("h") or greeting.startswith("H") and greeting.lower() != "hello":
        print("$20.")
    else:
        print("$100.")
main()
