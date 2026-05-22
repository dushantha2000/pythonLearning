
def vowels_checker (word,vowels):

    # covert word to lowercase
    word = word.lower()
    count = 0
    for char in word:
        if char in vowels:
            count = count + 1

    return count


word = input("Enter a word: ")
vowels ="aeiou"

result = vowels_checker(word,vowels)

print(result)
