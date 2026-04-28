#This Program places three integers given by the user into desending order starting for greatest to least greatest.

#Get integers from user.

first_number = int(input("Please enter the first integer: "))
second_number = int(input("Please enter the second integer: "))
third_number = int(input("Please enter the third integer: "))

#Lable variables.

desending_first = None
desending_second = None
desending_last = None

#If, Elif, Else structure to determine order of variables.

if (first_number <= second_number) and (first_number <= third_number) and (second_number <= third_number):

#If condition is true place varibles save values.

    desending_first = third_number
    desending_second = second_number
    desending_last = first_number

elif (second_number <= first_number) and (second_number <= third_number) and (first_number <= third_number):
    desending_first = third_number
    desending_second = first_number
    desending_last = second_number

elif (third_number <= second_number) and (third_number <= first_number) and (first_number <= second_number):
    desending_first = second_number
    desending_second = first_number
    desending_last = third_number

elif (first_number <= second_number) and (first_number <= third_number) and (third_number <= second_number):
    desending_first = second_number
    desending_second = third_number
    desending_last = first_number

elif (second_number <= first_number) and (second_number <= third_number) and (third_number <= first_number):
    desending_first = first_number
    desending_second = third_number
    desending_last = second_number
else:
    desending_first = first_number
    desending_second = second_number
    desending_last = third_number

#Print the result.

print(f'The ascending order is: {desending_last}, {desending_second}, {desending_first}')

