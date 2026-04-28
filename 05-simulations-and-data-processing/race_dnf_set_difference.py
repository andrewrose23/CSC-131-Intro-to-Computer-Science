#This program finds the registered runners that did not complete the run.

#Lable Variables.

registered_s = set()
completed_s = set()


#Set files name to None; allows for checking for open files in the close statements.
completed_run_file = None
registered_run_file = None



#Try/Except/Finally block that tries to open the files and run material; traps IO Errors and ensures files are closed.

try:
    completed_run_file = open("U10.2-CompletedParticipants1.txt", "r")
    registered_run_file = open("U10.2-RegisteredParticipants1.txt", "r")

#for name in file, add the striped name to registered set.

    for name in registered_run_file:
        registered_s.add(name.strip())

#for name in file, add the striped name to completed set.

    for name in completed_run_file:
        completed_s.add(name.strip())

#Get names that are in registered but not in completed.

    dnf = registered_s - completed_s

#Loop over dnf and print those names.

    for name in dnf:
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
    

