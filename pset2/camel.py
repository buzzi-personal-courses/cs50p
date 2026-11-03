def main():
    camel = input("camelCase: ")
    to_snake(camel)

def to_snake(str):
    for char in str: # treating the string as an array of chars; recreating the string, but as a loop of chars
        if char.isupper(): # when I see a Capitalized Char, I print _ and itself but lower
            print("_" + char.lower(), end="")
        else:
            print(char, end="") # if no Capitalize, keep going in rebuilding the string
    print() # need to end the line
main()
