'''column-1
def main():
    print_column(3)

def print_column(height):
    for _ in range(height):
        print("#")
    or
    print("#\n" * height, end="")

main()
'''

'''column-2
def main():
    height = int(input("what's the height? "))
    print_column(height)

def print_column(n):
    for _ in range(n):
        print("#")

main()
'''

'''row 1
def main():
    print_row(4)

def print_row(width):
    print("?" * width)

main()
'''


'''
def main():
    print_square(3)

def print_square(size):

    # for each row in square
    for i in range(size):

        #for each brick in row
        for j in range(size):

            # print brick
            print("#", end="")

        # within the inner loop: finished the row, next row
        print()
main()
'''

'''
def main():
    print_square(3)

def print_square(size):
    for i in range(size):
        print("#" * size)
main()
'''

def main():
    print_square(3)

def print_square(size):
    for i in range(size):
        print_row(size)

def print_row(width):
    print("#" * width)
main()
