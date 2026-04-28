
#This program that calculates the amount of time it takes until the zombie turnover rate is greater than the threshold.

#Set these variables to True for the while validation loops.

threshold_error = True
total_error = True
rate_error = True

#Three seperate validation loops to check and handle user inputs, if input works it sets while loop varaible to false and loop ends, else prints error and repeats loop.

while threshold_error:
    zombie_threshold = int(input("Zombie threshold (Zth): "))
    print()
    if zombie_threshold > 0:
        threshold_error = False
    else:
        print("\nPlease enter an integer greater than zero.\n")
        
while total_error: 
    total_zombies = int(input("Zombies on Day 0 (Z0): "))
    print()
    if total_zombies <= 0:
        print("\nPlease enter an integer greater than zero.\n")
    elif total_zombies > zombie_threshold:
        print("Please enter an integer less than or equal to the zombie threshold.")
    else:
        total_error = False

while rate_error:
    turn_rate = int(input("Zombie turn rate (Ztr): "))
    print()
    if turn_rate > 0:
        rate_error = False
    else:
        print("\nPlease enter an integer greater than zero.\n")

                        
#Function that gets passed the three zombie variables, and calculates the day count with zombie count for those days.

def zombie_takeover(total_zombies, zombie_threshold, turn_rate):

#Set day variable and create another total number variable for printing.
    
    day_count = 0
    turned_zombies = total_zombies

#print day count, total zombies, and the turnrate zombies.
    print()
    print(f"Day {day_count}")
    print(f"\tZ0 = {turned_zombies}")
    print(f"\tZtn = {total_zombies}")



#while loop that runs while total zombies is lower than the zombie threshold.

    while total_zombies <= zombie_threshold:

#turned zombies is the total number times the turn rate, the new total is the old total plus the turned number.

        turned_zombies = total_zombies * turn_rate
        total_zombies += turned_zombies

#Add to the day counter

        day_count += 1
        print()
        print(f"Day {day_count}")
        print(f"\tZ{day_count} = {turned_zombies}")
        print(f"\tZtn = {total_zombies}")
        
#print the values and return the total_zombies, and day_count.

    print()
    zombie_spell = "zombie" if zombie_threshold == 1 else "zombies"
    day_spell = "day" if day_count == 1 else "days"
    print(f"The minimum number of days to create more than {zombie_threshold} {zombie_spell} is {day_count} {day_spell}.")
    return total_zombies, day_count


#Call the zombie_takeover function and pass in the total_zombies, zombie_threshold, and turn_rate variables.
zombie_takeover(total_zombies, zombie_threshold, turn_rate)
    


