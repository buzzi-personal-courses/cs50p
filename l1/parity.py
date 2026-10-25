def main():
    x = int(input("what's x? "))
    if is_even(x):
        print("x is even. ")
    else:
        print("x is odd. ")

#def is_even(n):
#   if n % 2 == 0:
#        return True
#    else:
#        return False

# pythonic solution:
# def is_even(n):
#   return True if n % 2 == 0 else False

#best solution
def is_even():
    return n % 2 == 0

main()
