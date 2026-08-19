
def main() -> None:
    book_path = "books/frankenstein.txt"
    text = get_book_text(book_path)
    wc = get_book_wc(text)
    char_count = get_char_count(text)
    sorted_characters = chars_dict_to_sorted_list(char_count)
    print(f"Found {wc} total words")
    print(sorted_characters)



def get_book_text(path: str) -> str:
    with open(path) as f:
        return f.read()

from stats import get_book_wc

from stats import get_char_count

from stats import chars_dict_to_sorted_list

main()
