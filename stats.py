def count_words(text):
    return len(text.split())

def count_characters(text):
    final_dictionary = {}
    for char in text:
        if char.lower() not in final_dictionary:
            final_dictionary[char.lower()] = 0
        final_dictionary[char.lower()] += 1
    return final_dictionary

def sort_on(items):
    return items["num"]

def sort_chars(dict):
    new_list = []
    for i in dict:
        new_list.append({"char": i, "num": dict[i]}) 
    new_list.sort(reverse=True, key=sort_on)
    return new_list