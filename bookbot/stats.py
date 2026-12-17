def get_num_words(booktext: str) -> int:
    words = booktext.split()
    return len(words)

def get_num_chars(booktext: str) -> dict[str, int]:
    dictionary = {}
    lowercase = booktext.lower()
    for char in lowercase:
        if char not in dictionary:
            dictionary[char] = 1
        else:
            dictionary[char] += 1
    return dictionary

def sort_on(newdictionary: tuple[str, int]) -> int:
    return newdictionary[1]

def charsdict_sortedlist(dictionary: dict[str, int]) -> list[tuple[str, int]]:
    newdictionary = []
    for keys in dictionary:
        tuple = (keys, dictionary[keys])
        newdictionary.append(tuple)
    newdictionary = sorted(newdictionary, reverse=True, key=sort_on)
    return newdictionary
