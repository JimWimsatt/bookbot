
def main() -> None:
    book_path = "books/frankenstein.txt"
    text = get_book_text(book_path)
    wc = get_book_wc(text)
    print(f"Found {wc} total words")



def get_book_text(path: str) -> str:
    with open(path) as f:
        return f.read()

def get_book_wc(book_text: str) -> int:
    word_count = book_text.split()
    words = len(word_count)
    return words


main()
