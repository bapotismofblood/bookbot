import sys
from stats import words_in_book, num_each_char, sort_chars

def get_book_text(path_to_file):
    filepath = path_to_file
    with open(filepath) as f:
        file_contents = f.read()
        return file_contents 

def main():
    if len(sys.argv) <= 1:
       ##print("Usage: pythion3 main.py <path_to_book>")
       sys.exit("Usage: python3 main.py <path_to_book>") #Exit with error
    else:
       book_arg = sys.argv[1]

    ## book_path = book_arg
    f = get_book_text(book_arg)
    num_words = words_in_book(f)
    chars_dict = num_each_char(f)
    sorted = sort_chars(chars_dict)
  
   
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_arg}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words.")
    print("--------- Character Count -------")
    for key, value in sorted.items():
        print(f"{key}: {value}")
    print("============= END ===============")

main()