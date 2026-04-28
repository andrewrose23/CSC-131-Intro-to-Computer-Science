burro_stop_count = 1
distance_to_go = 1000.0
total_time = 0.0




def burro_speed(time_walked, stop_count, distance_to_go, total):

    speed = 1.0 / stop_count

    distance = speed * time_walked

    distance_to_go -= distance
    total_time += time_walked
    stop_count += 1


    return stop_count, distance_to_go, total_time



def main():

    last_time = 0.0
    stop_count = 1
    distance_left = distance_to_go
    total = total_time
    
    try:
        infile = open("U8.1-Data1.txt", "r")
        try:
            for line in infile:
                time_mark = int(line.strip())
                time_walked = time_mark - last_time
                last_time = time_mark
                
                stop_count, distance_left, total = burro_speed(time_walked, stop_count, distance_left, total)
            
               
        except ValueError as error:
                print(f"Error: Non-numberic data found in file.\n{error}")

        finally:
            infile.close()
        
    except IOError as error:
        print(f"Error: Cannot open data file.\n{error}")
        return

    if distance_left > 0:
        time_remainder = distance_left * stop_count
        total += time_remainder
        distance_left = 0.0
    


    print(total)

main()
        






        
