
def largest_number_cal(number_list):
    largest_number = number_list[0]

    for number in number_list:
        if number > largest_number:
            largest_number = number
    return largest_number

number_list = []

for i in range(5):
    number = int(input("Enter number : "))
    number_list. append(number)

result = largest_number_cal(number_list)

print(result)
