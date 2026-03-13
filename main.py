import sys
from stats import *
def main():
    if len(sys.argv) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    ##get_book_text("books/frankenstein.txt")
    book_path = sys.argv[1]
    nice = get_words_count(book_path)
    derp = get_char_count(book_path)
    derp2 = sorted_dictionary(derp)
    print_report(book_path,nice, derp2)

main()