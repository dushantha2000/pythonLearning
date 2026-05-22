grade = int(input("Enter your Grade in your exam"))

if grade <= 0 and grade < 100:
    print("invalid masks")
elif grade < 35 :
    print("Grade : F")
elif grade <=49 :
    print("Grade : S")
elif grade <= 74 :
    print("Grade : C")
elif grade <=89 :
    print("Grade : B")
else:
    print("Grade : A")
