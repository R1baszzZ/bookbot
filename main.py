from stats import get_book_text, count_words, distinct_characters, report, list_of_dict
import sys


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)    
    
    book_frankenstein_path = sys.argv[1]
    
    book_text = get_book_text(book_frankenstein_path)
    
    word_count = count_words(book_text)

    dict_of_characters_count = distinct_characters(book_text)

    list_sorted = list_of_dict(dict_of_characters_count)

    report(list_sorted, word_count, book_frankenstein_path)
    print(sys.argv)

main()  