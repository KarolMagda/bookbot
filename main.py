import sys
from stats import count_words, count_characters, sort_chars

def main():
    arg_list = sys.argv
    if len(arg_list) != 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    file_path = arg_list[1]
    # books/frankenstein.txt
    char_number = count_characters(get_book_text(file_path))

    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {file_path}...")
    print("----------- Word Count ----------")
    print(f"Found {count_words(get_book_text(file_path))} total words")
    print("--------- Character Count -------")
    for i in sort_chars(char_number):
        if i["char"].isalpha():
            print(f"{i["char"]}: {i["num"]}")
    print("============= END ===============")


def get_book_text(file_path):
    with open(file_path) as f:
        return f.read()

main()