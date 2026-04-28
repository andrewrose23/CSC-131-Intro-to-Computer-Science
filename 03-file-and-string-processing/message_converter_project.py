infile = open("U4.1-Data1.txt", "r")
counter = 0
letters_to_convert = infile.readline()
letters_to_convert = letters_to_convert.rstrip("\r\n")

varible1 = "U"
varible2 = "W"
varible3 = "X"
varible4 = "Z"
new_varible1 = "W"
new_varible2 = "WU"
new_varible3 = "Z"
new_varible4 = "ZX"
ucount = 0
wcount = 0
xcount = 0
zcount = 0

converted_message = ""

while len(letters_to_convert) != counter :
    
    if letters_to_convert[counter] == varible1:
        converted_message += new_varible1
        wcount += 1
    elif letters_to_convert[counter] == varible2:
        converted_message += new_varible2
        wcount += 1
        ucount += 1
    elif letters_to_convert[counter] == varible3:
        converted_message += new_varible3
        zcount += 1
    else:
        converted_message += new_varible4
        zcount += 1
        xcount += 1

    counter += 1
print(f"Original message = {letters_to_convert}\n")
print(f"New message = {converted_message}")
print(f"Number of \'U\'s = {ucount}")
print(f"Number of \'W\'s = {wcount}")
print(f"Number of \'X\'s = {xcount}")
print(f"Number of \'Z\'s = {zcount}")
