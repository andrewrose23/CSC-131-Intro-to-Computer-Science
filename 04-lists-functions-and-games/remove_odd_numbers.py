number_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def remove_odds(number_list):
    new_list = []
    for number in number_list:
        if number % 2 != 0:
            new_list.append(number)
        else:
            pass
    print(new_list)
    return new_list

remove_odds(number_list)

            
        
   
