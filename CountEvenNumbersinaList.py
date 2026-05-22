number_list =[]

for i in range(5):
    num = int (input("Enter a number :"))
    number_list.append(num)
    
even_count = 0
for num in number_list:
    if num % 2 == 0:
        even_count = even_count + 1 
print("Count of even numbers in the list is : ", even_count)
