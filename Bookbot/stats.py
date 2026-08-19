def get_book_wc(book_text: str) -> int:
    word_count = book_text.split()
    words = len(word_count)
    return words

def sort_on(book_text: tuple[str, int]) -> int:
    return book_text[1]


def get_char_count(book_text:str) -> dict[str, int]:
    char_count = {}
    for char in book_text.lower():
        if char in char_count:
            char_count[char] = char_count[char] + 1
        else:
            char_count[char] = 1
    return char_count

def chars_dict_to_sorted_list(char_count:dict[str, int]) -> list[tuple[str, int]]:
    chars_dict = []
    for char in char_count:
        count = char_count[char]
        characters = (char, count)
        chars_dict.append(characters)
    sorted_chars = sorted(chars_dict, reverse = True, key = sort_on)
    return sorted_chars
