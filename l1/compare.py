x = int(input("what's x? "))
y = int(input("what's y? "))

if x < y:
    print("x is less than y.")
elif x > y:
    print("y is less than x.")
else:
    print("x & y are equal.")

# or
if x > y or x < y:
    print("x & y are not equal.")
else:
    print("x & y are equal.")

# same result as the or one, just better
if x != y:
    rint("x & y are not equal.")
else:
    print("x & y are equal.")
