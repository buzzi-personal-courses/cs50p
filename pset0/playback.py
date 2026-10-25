def main():
    sentence = input("type sentence here: ")
    print(playback(sentence))

def playback(input):
    return input.replace(" ", "...")

main()
