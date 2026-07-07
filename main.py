def get_book_text(file_path: str) -> str:
    with open(file_path) as file:
        return file.read()


def main() -> None:
    frankenstein_path = "./books/frankenstein.txt"

    frankenstein: str = ""
    try:
        frankenstein = get_book_text(frankenstein_path)
    except OSError as e:
        print(f"Couldn't open the book: {e}")
    print(frankenstein)


if __name__ == '__main__':
    main()
