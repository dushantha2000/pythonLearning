def find_numbers (main_list):

    duplicate_list =[]
    for number in main_list:
        if number in duplicate_list:
            continue
        count = main_list.count(number)
        if count > 1:
            duplicate_list.append(number)
        
    return duplicate_list


numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2, 3]
result = find_numbers(numbers)
print(result)