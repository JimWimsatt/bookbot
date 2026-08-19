import sys

if len(sys.argv) < 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

def main() -> None:
    book_path = sys.argv[1]
    text = get_book_text(book_path)
    wc = get_book_wc(text)
    char_count = get_char_count(text)
    sorted_characters = chars_dict_to_sorted_list(char_count)
    print_report(book_path, wc, sorted_characters)


def get_book_text(path: str) -> str:
    with open(path) as f:
        return f.read()

def print_report(path:str, count: int, sorted_chars):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f"Found {count} total words")
    print("--------- Character Count -------")
    for char in sorted_chars:
        if char[0].isalpha():
            print(f"{char[0]}: {char[1]}")
    print("============= END ===============")




from stats import get_book_wc

from stats import get_char_count

from stats import chars_dict_to_sorted_list

main()
