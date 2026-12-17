import sys
if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)

def get_book_text(filepath: str) -> str:
    with open(filepath) as f:
        file_contents = f.read()
    return file_contents

bookpath = sys.argv[1]

def yomama():
    book_contents = get_book_text(bookpath)
    return book_contents
book_contents: str = yomama()

from stats import get_num_words, get_num_chars, charsdict_sortedlist

count_words: int = get_num_words(book_contents)
count_chars: dict[str, int] = get_num_chars(book_contents)
tuple_chars: list[tuple[str, int]] = charsdict_sortedlist(count_chars)

def print_report(bookpath: str, count_words: int, tuple_chars: list[tuple[str, int]]):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {bookpath}")
    print("----------- Word Count ----------")
    print(f"Found {count_words} total words")
    print("--------- Character Count -------")
    for chars, count in tuple_chars:
        # chars = tuple
        if chars.isalpha():
            print(f"{chars}: {count}")
    print("============= END ===============")

print_report(bookpath, count_words, tuple_chars)
