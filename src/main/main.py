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
    frankenstein_path = "books/frankenstein.txt"

    frankenstein: str = ""
    try:
        frankenstein = get_book_text(frankenstein_path)
    except OSError as e:
        print(f"Couldn't open the book: {e}")
    print_report(
        frankenstein_path,
        num_of_words(frankenstein),
        sorted_char_list(char_occurrence_dict(frankenstein))
    )


if __name__ == '__main__':
    main()
