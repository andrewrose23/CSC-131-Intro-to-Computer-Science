#This Program retrieves five integer inputs from the user then determines if there are more or less than three common values.

#Get five integer values from the user.

first_number = int(input("Enter the first integer: "))
second_number = int(input("Enter the second integer: "))
third_number = int(input("Enter the third integer: "))
fourth_number = int(input("Enter the fourth integer: "))
fifth_number = int(input("Enter the fifth integer: "))

#If, Elif, Else structure that compares the values to determine if there are more than three integers and prints if this condition is true.

if first_number == second_number and first_number == third_number:
    print("There are at least three integers that are the same.")
    
elif first_number == second_number and first_number == fourth_number:
    print("There are at least three integers that are the same.")
   
elif first_number == second_number and first_number == fifth_number:
    print("There are at least three integers that are the same.")
   
elif first_number == third_number and first_number == fourth_number:
    print("There are at least three integers that are the same.")
  
elif first_number == third_number and first_number == fifth_number:
    print("There are at least three integers that are the same.")
   
elif first_number == fourth_number and first_number == fifth_number:
    print("There are at least three integers that are the same.")
    
elif second_number == third_number and second_number == fourth_number:
    print("There are at least three integers that are the same.")
  
elif second_number == third_number and second_number == fifth_number:
    print("There are at least three integers that are the same.")
    
elif second_number == fourth_number and second_number == fifth_number:
    print("There are at least three integers that are the same.")

elif third_number == fourth_number and third_number == fifth_number:
    print("There are at least three integers that are the same.")

#Else condition to catch if there is not three identical values and print this information.

else:
    print("There are NOT at least three integers that are the same.")

