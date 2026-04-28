Disc1 = 1
Disc2 = 5
Disc3 = 10
Disc4 = 50
Disc5 = 100
Disc6 = 500
Disc7 = 1000
number_of_throws = 0
counter = 1
Beginning_Distance = Distance = int(input("Enter the distance in feet: "))
Total_number_of_throws = 0


while (Distance > 0):
    number_of_throws = int(Distance / Disc7)
    Distance %= Disc7
    print(f"\nNumber of disk {Disc7}: {number_of_throws}")
    Total_number_of_throws += number_of_throws
    number_of_throws = int(Distance / Disc6)
    Distance %= Disc6
    print(f"Number of disk {Disc6}: {number_of_throws}")
    Total_number_of_throws += number_of_throws

    
    number_of_throws = int(Distance / Disc5)
    Distance %= Disc5
    print(f"Number of disk {Disc5}: {number_of_throws}")
    Total_number_of_throws += number_of_throws

    number_of_throws = int(Distance / Disc4)
    Distance %= Disc4
    print(f"Number of disk {Disc4}: {number_of_throws}")
    Total_number_of_throws += number_of_throws

    
    number_of_throws = int(Distance / Disc3)
    Distance %= Disc3
    print(f"Number of disk {Disc3}: {number_of_throws}")
    Total_number_of_throws += number_of_throws

    
    number_of_throws = int(Distance / Disc2)
    Distance %= Disc2
    print(f"Number of disk {Disc2}: {number_of_throws}")
    Total_number_of_throws += number_of_throws


    number_of_throws = int(Distance / Disc1)
    Distance %= Disc1
    print(f"Number of disk {Disc1}: {number_of_throws}")
    Total_number_of_throws += number_of_throws


print(f"\nTotal number of throws to exactly cover ({Beginning_Distance}) feet is {Total_number_of_throws}.")
    
    
