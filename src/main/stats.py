from functools import reduce


def num_of_words(book: str) -> int:
    return len(book.split())


def char_occurrence_dict(book: str) -> dict[str, int]:
    return reduce(
            lambda dic, char:
            dic | {char: 1 if char not in dic else dic[char] + 1},
            book.lower(),
            {}
        )


def sorted_char_list(dic: dict[str, int]) -> list[tuple[str, int]]:
    return sorted(
            list(map(
                lambda char: (char, dic[char]),
                dic
            )),
            key=lambda tpl: tpl[1],
            reverse=True
        )
