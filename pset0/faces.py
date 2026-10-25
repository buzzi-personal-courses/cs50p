def main():
    emoticon = input("insert emoticon here: ")
    print(convert(emoticon))

def convert(emoticon):
    return emoticon.replace(":)", "🙂").replace(":(", "🙁")

main()
