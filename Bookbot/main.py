
def main() -> None:
    book_path = "books/frankenstein.txt"
    text = get_book_text(book_path)
    wc = get_book_wc(text)
    print(f"Found {wc} total words")



def get_book_text(path: str) -> str:
    with open(path) as f:
        return f.read()

from stats import get_book_wc


main()
