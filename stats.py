book_frankenstein_path = 'books/frankenstein.txt'

def get_book_text(file_text_path):
    with open(file_text_path) as f:
        file_content = f.read()
        return file_content
    
def count_words(text):
    words = text.split()
    counted_words = len(words)
    counted_words_print = f"Found {counted_words} total words"
    return counted_words_print

def distinct_characters(text):
    text_lower = text.lower()
    unique = {}
    for char in text_lower:
        if char not in unique:
            unique[char] = 1
        else:
            unique[char] += 1
    return unique

def sort_on(items):
    return items["num"]

def report(text_sorted, count_words):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_frankenstein_path}...")
    print("----------- Word Count ----------")
    print(count_words)
    print("--------- Character Count -------")

    
    print("============= END ===============")

def list_of_dict(dict):
    list_dict = []
    
    for key, value in dict.items():
        small_dict = {'char': key, 'num': value}
        list_dict.append(small_dict)
    
    list_dict.sort(reverse=True, key=sort_on)

    for item in list_dict:
        print(item)
    return list_dict
