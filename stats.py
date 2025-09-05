'''
A method for derterming the number of words in a book.
'''
def count_words(book_text):
    words = book_text.split()
    num_words = len(words)
    return num_words

'''
A method for counting the number of each character in a book.
Case insensitive.
'''
def count_characters(book_text):
    char_count = {}
    for char in book_text:
        char = char.lower()
        if char in char_count:
            char_count[char] += 1
        else:
            char_count[char] = 1
    return char_count

'''
A method for sorting the character counts in descending order.
'''
def sorted_character_counts(char_count):
    sorted_chars = sorted(char_count.items(), key=lambda x: x[1], reverse=True)
    return sorted_chars