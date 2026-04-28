running_total = 0
counter = int(0)
user_binary = (input("Give binary to decimal number: "))
reverse_binary = user_binary[::-1]

while len(reverse_binary) > counter :
    
    if int(reverse_binary[counter]) == 1:
        
        running_total += 2 ** counter
        
    counter += 1

print(running_total)

