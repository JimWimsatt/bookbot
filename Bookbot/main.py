
def main() -> None:
    book_path = "books/frankenstein.txt"
    text = get_book_text(book_path)
    wc = get_book_wc(text)
    character_count = get_char_count(text)
    print(f"Found {wc} total words")
    print(character_count)



def get_book_text(path: str) -> str:
    with open(path) as f:
        return f.read()

from stats import get_book_wc

from stats import get_char_count

main()
