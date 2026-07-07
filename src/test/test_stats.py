from src.main.stats import num_of_words, char_occurrence_dict, sorted_char_list
import unittest


cases_num_of_words: dict[str, int] = {
    "": 0,
    "Hello": 1,
    "Hello, my name is Robin.": 5,
}


class TestNumOfWords(unittest.TestCase):
    def test(self) -> None:
        for cas in cases_num_of_words:
            self.assertEqual(num_of_words(cas), cases_num_of_words[cas])


cases_char_occurrence_dict: dict[str, dict[str, int]] = {
    "": {},
    "Hello": {
            "h": 1,
            "e": 1,
            "l": 2,
            "o": 1,
        },
    "Robin Frodl!": {
            "r": 2,
            "o": 2,
            "b": 1,
            "i": 1,
            "n": 1,
            " ": 1,
            "f": 1,
            "d": 1,
            "l": 1,
            "!": 1,
        },

}


class TestCharOccurrenceDict(unittest.TestCase):
    def test(self) -> None:
        for cas in cases_char_occurrence_dict:
            self.assertEqual(char_occurrence_dict(cas),
                             cases_char_occurrence_dict[cas])


class TestSortedCharList(unittest.TestCase):
    def test_empty(self) -> None:
        self.assertEqual(sorted_char_list({}), [])

    def test_single(self) -> None:
        self.assertEqual(sorted_char_list({"a": 1}), [("a", 1)])

    def test_bigger(self) -> None:
        test_case = {
            "a": -1,
            "b": 4,
            "h": 0,
            "t": 7,
            "!": 1,
            " ": 1,
        }
        expected = [
            ("t", 7),
            ("b", 4),
            ("!", 1),
            (" ", 1),
            ("h", 0),
            ("a", -1),
        ]
        self.assertEqual(sorted_char_list(test_case), expected)


if __name__ == '__main__':
    unittest.main()
