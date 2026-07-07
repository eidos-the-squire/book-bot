from stats import num_of_words, char_occurrence_dict, sorted_char_list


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
    print(f"Found {num_of_words(frankenstein)} total words")
    #frankenstein_char_occurrence_dict = char_occurrence_dict(frankenstein)
    #print(frankenstein_char_occurrence_dict)
    print(sorted_char_list(char_occurrence_dict(frankenstein)))


if __name__ == '__main__':
    main()
