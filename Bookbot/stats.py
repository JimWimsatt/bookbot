def get_book_wc(book_text: str) -> int:
    word_count = book_text.split()
    words = len(word_count)
    return words
