MEDIA_TYPES = {
    ".gif": "image/gif",
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".pdf": "application/pdf",
    ".txt": "text/plain",
    ".zip": "application/zip",
}


def get_media_type(filename):
    name = filename.strip().lower()
    for ext, mime in MEDIA_TYPES.items():
        if name.endswith(ext):
            return mime
    return "application/octet-stream"


def main():
    filename = input("File name: ")
    print(get_media_type(filename))


if __name__ == "__main__":
    main()
