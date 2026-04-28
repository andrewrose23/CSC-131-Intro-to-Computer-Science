#This program finds the registered runners that did not complete the run.

#Lable Variables.

run_dict = dict()

#Set files name to None; allows for checking for open files in the close statements.
completed_run_file = None
registered_run_file = None



#Try/Except/Finally block that tries to open the files and run material; traps IO Errors and ensures files are closed.

try:
    completed_run_file = open("U10.1-CompletedParticipants1.txt", "r")
    registered_run_file = open("U10.1-RegisteredParticipants1.txt", "r")


#For loop with a if/else block; iterates over each line in the registered run file, checks for the name in the dictonary.
#If the name is in the dictonary increase its count, else set the count to 1.
    for name in registered_run_file:
        clean_name = name.strip()
        if clean_name in run_dict:
            run_dict[clean_name] = run_dict[clean_name] + 1
        
        else:
            run_dict[clean_name] = 1

#For loop that iterates over each line in completed_run_file; if name is in dictonary "name" completed the race; subtract one from count.
    
    for name in completed_run_file:
        if name.strip() in run_dict:
            run_dict[name.strip()] = run_dict[name.strip()] - 1
        else:
            pass

#Iterate over the entire dictionary; if a name has the value of 0, print the name.
    
    for name in run_dict:
        if run_dict[name] > 0:
            print(name)

#Traps IOErrors.
            
except IOError as err:
    print(err)

#Finally close the file, tests for None, if file was opened then it will be closed.

finally:
    if completed_run_file is not None:
        completed_run_file.close()
    if registered_run_file is not None:
        registered_run_file.close()
    

