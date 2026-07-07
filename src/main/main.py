import sys
from stats import num_of_words, char_occurrence_dict, sorted_char_list


def get_book_text(file_path: str) -> str:
    with open(file_path) as file:
        return file.read()


def print_report(
    book_path: str,
    word_count: int,
    char_counts: list[tuple[str, int]],
) -> None:
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    print("----------- Word Count ----------")
    print(f"Found {word_count} total words")
    print("--------- Character Count -------")
    for tpl in filter(lambda t: t[0].isalpha(), char_counts):
        print(f"{tpl[0]}: {tpl[1]}")
    print("============= END ===============")


def main() -> None:
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]

    book: str = ""
    try:
        book = get_book_text(book_path)
    except OSError as e:
        print(f"Couldn't open the book: {e}")
        sys.exit(1)
    print_report(
        book_path,
        num_of_words(book),
        sorted_char_list(char_occurrence_dict(book))
    )


if __name__ == '__main__':
    main()
