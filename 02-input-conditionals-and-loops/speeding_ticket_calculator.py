amount_over = 0
speedlimit = int(input("What is the speed limit? "))
speed = int(input("What was the vehicle speed? "))

amount_over = speed - speedlimit

if 0 > amount_over >= -10:
    print("Ticket of 50$")
elif 6 <= amount_over <= 20:
    print("Ticket of 75$")
elif 21 <= amount_over <= 40:
    print("Ticket of 150$")
elif amount_over > 40:
    print("Ticket of 300$")
else:
    print("No ticket")


if 0 > amount_over and amount_over >= -10:
    print("Ticket of 50$")
elif 6 <= amount_over and amount_over <= 20:
    print("Ticket of 75$")
elif 21 <= amount_over and amount_over <= 40:
    print("Ticket of 150$")
elif amount_over > 40:
    print("Ticket of 300$")
else:
    print("No ticket")
