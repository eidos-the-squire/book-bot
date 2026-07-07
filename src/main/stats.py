from functools import reduce


def num_of_words(book: str) -> int:
    return len(book.split())


def char_occurrence_dict(book: str) -> dict[str, int]:
    #def add_char_to_dict(dic: dict[str, int], char: str) -> dict[str, int]:
    #    if char not in dic:
    #        dic[char] = 1
    #    else:
    #        dic[char] += 1
    #    return dic

    return reduce(
            lambda dic, char:
            dic | {char: 1 if char not in dic else dic[char] + 1},
            book.lower(),
            {}
        )
