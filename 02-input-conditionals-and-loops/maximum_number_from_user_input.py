#Establish Variables.
counter = 1
maximum_int = 0

#Create a loop that runs five times then stops.
while (counter <= 5):

#Input Statement to collect five numbers from user.
    user_number = int(input("Enter an integer:"))

#If the max int variable is less than the new number it becomes that number. 
    if (maximum_int < user_number):
        maximum_int = user_number
        
#Loop counter        
    counter = counter + 1
    
#Print the results    
print (f"The maximum integer is: {maximum_int}")
