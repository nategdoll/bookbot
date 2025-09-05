import sys
from stats import count_words, count_characters, sorted_character_counts

'''
This module contains a function to read the contents of a book from a text file.
'''
def get_book_text(path_to_file):
    with open(path_to_file) as file:
        contents = file.read()
    return contents

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)

    book_loc = sys.argv[1]

    # Gather the data about the book
    book_text = get_book_text(book_loc)
    num_words = count_words(book_text)
    char_count = count_characters(book_text)
    sorted_chars = sorted_character_counts(char_count)

    # Print the report
    print(f'============ BOOKBOT ============')
    print(f'Analyzing book found at {book_loc}...')
    print(f'----------- Word Count ----------')
    print(f'Found {num_words} total words')
    print(f'--------- Character Count -------') 
    for char, count in sorted_chars:
        if char.isalpha():
            print(f"{char}: {count}")
    print('============= END ===============')


main()