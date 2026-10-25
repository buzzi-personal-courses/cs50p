
def main():
    file_name = input("file name: ")
    extension_to_MIME(file_name)


def extension_to_MIME(file):
    if file.lower().strip().endswith(".gif"):
        print("image/gif")
    elif file.lower().strip().endswith(".jpg") or file.lower().endswith(".jpeg"):
        print("image/jpeg")
    elif file.lower().strip().endswith(".png"):
        print("image/png")
    elif file.lower().strip().endswith(".pdf"):
        print("application/pdf")
    elif file.lower().strip().endswith(".txt"):
        print("text/plain")
    elif file.lower().strip().endswith(".zip"):
        print("application/zip")
    else:
        print("application/octet-stream")
main()


'''
# solution 2: use . to split
def main():
    file = input("file name: ")
    file_title, file_extension = file.split(".", 1)
    extension_to_MIME(file_extension)

def extension_to_MIME(extension):
    if extension.lower() == "gif":
        print("image/gif")
    elif extension.lower() == "jpg" or extension.lower() == "jpeg":
        print("image/jpeg")
    elif extension.lower() == "png":
        print("image/png")
    elif extension.lower() == "pdf":
        print("application/pdf")
    elif extension.lower() == "txt":
        print("text/plain")
    elif extension.lower() == "zip":
        print("application/zip")
    else:
        print("application/octet-stream")
main()
'''
