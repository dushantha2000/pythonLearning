def find_second_largest(numbers):
    largest =numbers[0]
    second_largest = None
    for num in numbers:
        if num > largest:
            second_largest = largest
            largest = num
        elif num != largest and (second_largest is None or num > second_largest):
            second_largest = num
    return second_largest
    
  
numbers = [4, 8, 2, 10, 6]
second_largest = find_second_largest(numbers)
print("The second largest number is:", second_largest)