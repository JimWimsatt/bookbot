def get_book_wc(book_text: str) -> int:
    word_count = book_text.split()
    words = len(word_count)
    return words

def get_char_count(book_text:str) -> dict[str, int]:
    char_count = {}
    for char in book_text.lower():
        if char in char_count:
            char_count[char] = char_count[char] + 1
        else:
            char_count[char] = 1
    return char_count
