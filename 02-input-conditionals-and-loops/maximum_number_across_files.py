#Establish Variables
counter = 1
maximum_int = 0
line = 0

#While loop that repeats four times
while (counter <= 4):

#filename loop that replaces the number for the file with each iteration of the counter.
    filename = (f"U2.2-Data{counter}.txt")

#Open the file in read
    infile = open(filename, "r")

#While the line is not an empty string run this loop
    while line != "" :

#Reads next file line and assigns it to line variable
         line = infile.readline()

#Removes new line 

#Checks for number before running
         if line != "" :

#Converts both numbers to integers then if the new number (line) is greater than old number (maximum_int) 
# assign that new number to the old variable.
            if (int(line) > int(maximum_int)) :
                  maximum_int = line
    print(f"The maximum integer is: {maximum_int}")

#Print maximum integer for that file.
         
#Increase the counter for the while loop, reset the line number and maximum_int value so it starts back at zero.
    counter += 1
    line = 0
    maximum_int = 0
    

#Close file
    infile.close()
