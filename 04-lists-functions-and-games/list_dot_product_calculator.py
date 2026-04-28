

first_list = [1, 2, 3]
second_list = [1, 2, 3]

def calc_sum(first_list, second_list):
    total = 0
    for count in range (len(first_list)):
        total += first_list[count] * second_list[count]
    print(total)
    return total

calc_sum(first_list, second_list)
