VOWELS = ["a", "A", "e", "E", "i", "I", "o", "O", "u", "U"]

def main():
    str = input("Input: ")
    no_vowel(str)


def no_vowel(str):
    # with this I'm rebuilding the original string char by char. I thought I needed this, since to remove vowels, vowels needed to be there in the first place.
    # turns out I'm just rebuilding a new string by only adding consonants, so this is useless.
    # I still thought it was cool to learn.
    '''
    og_str = []
    for char in str:
        og_str.append(char)
        '''

    new_str = []
    for char in str:
        if char not in VOWELS:
            consonant = char
            new_str.append(consonant)
    print(''.join(new_str))

main()
