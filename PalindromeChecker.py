def checker (world , palindrome):
    for char in world:
        palindrome = char + palindrome
    
    if world == palindrome:
        return "The word is a palindrome"
    else:        
        return "The word is not a palindrome"
    
    
word = input("Enter a word: ")
palindrome = input("Enter a palindrome: ")
result = checker(word,palindrome)

print(result)