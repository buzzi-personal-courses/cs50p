name = input("what's your name? ")

''' naive solution:
if name == "Harry":
    print("gryffindor")
elif name == "Hermione":
    print("Gryffindor")
elif == "Ron":
    print("Gryffindor")
elif == "Draco":
    print("Slytherin")
else:
    print("who?")
'''

match name:
    case "Harry" | "Hermione" | "Ron":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print("who?")
