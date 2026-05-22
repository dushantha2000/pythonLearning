

def reverse_word (word):

    reversed_word = ""
    for char in word :
        reversed_word = char + reversed_word

    return reversed_word

word = input("Enter  word :")
result = reverse_word(word)
print(result)
