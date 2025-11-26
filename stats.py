def words_in_book(book_text):
    words = book_text.split()
    return len(words)


def num_each_char(book_text):
    lower_str = book_text.lower()
    num_char = {}
    chars = list(lower_str)
    for char in chars:
        if char in num_char:
            num_char[char] += 1
        else:
            num_char[char] = 1
    return num_char

def sort_chars(num_char):
    sorted_char = {}
    sort_char = sorted(num_char)
    for char in sort_char:
        if char.isalpha():
            sorted_char[char] = num_char[char]
    return sorted_char