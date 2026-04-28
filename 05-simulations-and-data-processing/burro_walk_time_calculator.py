#This program calculates the total ammount of time it takes for Scratchy to complete 1000 meters in seconds.

#Lable variables

distance_to_go = 1000.0
total_time = 0.0



#This function calculates the speed at which burro is walking, the time in seconds, and the remaining distance.

def burro_speed(time_walked, stop_count, distance_to_go, total):

    speed = 1.0 / stop_count

    distance = speed * time_walked

    distance_to_go -= distance
    total += time_walked
    stop_count += 1


    return stop_count, distance_to_go, total

#Main function that handles IOErrors and ValueErrors, and finalizes the calculations for the total time.

def main():

#Lable local variables
    
    last_time = 0.0
    stop_count = 1
    distance_left = distance_to_go
    total = total_time
    error_number = False

#Nested try, except block that filters IOError first, if it passes then filters for ValueErrors, finally closes the file.
    try:
        infile = open("U8.1-Data1.txt", "r")
        try:

#For loop that iterates over the entire file, saves the time give as an integer, subtracts previous time, then calls the burro_speed function.

            for line in infile:
                time_mark = int(line)
                time_walked = time_mark - last_time
                last_time = time_mark

#Assigns variables to values from burro_speed function, passes said variables to the function.
                
                stop_count, distance_left, total = burro_speed(time_walked, stop_count, distance_left, total)
            
               
        except ValueError as error:
                print(f"A non-numeric value was detected.\n{error}")

#Sets error value to True if error so that the final block doesnt run if there is an issue.

                error_number = True

        finally:
            infile.close()
        
    except IOError as error:
        print(f"An error occurred attempting to open the file.\n{error}")
        return

#Final block that calculates the remaining distance and multiplies by the final stop value, adds this final time value to the total.
#Only runs if error_number is still false.

    if not error_number:
        if distance_left > 0:
            time_remainder = distance_left * stop_count
            total += time_remainder
            distance_left = 0.0
        print(f"The total time for Scratchy to walk 1000 meters is {round(total)} seconds.")

#Calls main function.

main()
        






        
