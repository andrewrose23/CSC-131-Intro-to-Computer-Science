#Open the file in read mode.
infile = open("U2.2-DataX.txt", "r")

#Reads first line from the file
line = infile.readline()

#Converts line to integer
maximum_int = int(line)

#Starts a while loop that runs until the end of file.
while line != "" :
    file_number = int(line)

#Checks for the maximum number, if new number is the max it assigns it to maximum_int
    if file_number > maximum_int:
        maximum_int = file_number
    line = infile.readline()

#Closes File
infile.close()

#Prints the result
print(f"The maximum integer is: {maximum_int}")
