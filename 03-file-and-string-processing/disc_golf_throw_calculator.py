#This program will calculate the amount of throws and the number of disks for a given distance.

#Lable Variables

Disc1 = 1
Disc2 = 5
Disc3 = 10
Disc4 = 50
Disc5 = 100
Disc6 = 500
Disc7 = 1000
number_of_throws = 0
counter = 1

#Get the distance from the user, set number of throws to zero.

Beginning_Distance = Distance = int(input("Enter the distance in feet: "))
Total_number_of_throws = 0

#While loop that iterates until the distance is zero

while (Distance > 0):

#Set the variable number_of_throws equal to the interger of the Distance divided by each disc.
    
    number_of_throws = int(Distance / Disc7)

#Get the remainder of distance divided by disc and set it equal to distance variable.
    
    Distance %= Disc7

#Print the result.
    
    print(f"\nNumber of disk ({Disc7}) = {number_of_throws}")

#Start a running total for the number of throws.
    
    Total_number_of_throws += number_of_throws

#Repeat for each disc size until distance equals zero.
    
    number_of_throws = int(Distance / Disc6)
    Distance %= Disc6
    print(f"Number of disk ({Disc6}) = {number_of_throws}")
    Total_number_of_throws += number_of_throws

    
    number_of_throws = int(Distance / Disc5)
    Distance %= Disc5
    print(f"Number of disk ({Disc5}) = {number_of_throws}")
    Total_number_of_throws += number_of_throws

    number_of_throws = int(Distance / Disc4)
    Distance %= Disc4
    print(f"Number of disk ({Disc4}) = {number_of_throws}")
    Total_number_of_throws += number_of_throws

    
    number_of_throws = int(Distance / Disc3)
    Distance %= Disc3
    print(f"Number of disk ({Disc3}) = {number_of_throws}")
    Total_number_of_throws += number_of_throws

    
    number_of_throws = int(Distance / Disc2)
    Distance %= Disc2
    print(f"Number of disk ({Disc2}) = {number_of_throws}")
    Total_number_of_throws += number_of_throws


    number_of_throws = int(Distance / Disc1)
    Distance %= Disc1
    print(f"Number of disk ({Disc1}) = {number_of_throws}")
    Total_number_of_throws += number_of_throws

#Print the result.

print(f"\nThe total number of throws to exactly cover {Beginning_Distance} feet is {Total_number_of_throws}.")
    
    
