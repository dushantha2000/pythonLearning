number_1 = int(input("Enter number 1 :"))
operation = input("Enter Operation (+ . - . / . *)")
number_2 = int(input("Enter number :"))

if operation == "+":
    print(number_1+number_2)
elif operation =="-":
    print(number_1-number_2)
elif operation =="/":
    print(number_1/number_2)
elif operation == "*":
    print(number_1*number_2)
else:
    print("Please Add correct Operation")
