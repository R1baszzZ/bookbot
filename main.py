from stats import get_book_text, count_words, distinct_characters, report, book_frankenstein_path



def main():
    book_text = get_book_text(book_frankenstein_path)
    # print(book_text)
    
    # print(count_words(book_text))

    # print(distinct_characters(book_text))
    # print(report(distinct_characters(book_text)))

    dict_of_characters_count = distinct_characters(get_book_text(book_frankenstein_path))

    
    

main()  