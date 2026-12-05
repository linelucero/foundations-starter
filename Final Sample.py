# Aline Valenzuela-Lucero
# CSC 110 - 01
# 11/28/2026
#---------------------------------------------------------------------------------------------------------------------------------------------------------------------
# DO NOT EDIT
names = []
num = []
alph = []
# end

#hint: dont forget to make your list changes global so that they can be seen on main function...

def get_names():
    # User name input
    
    """In this function, the user is asked to input names with no spaces, using the while loop that remains active
        if at the end the user input is 'Y'. Before the loop begins, the keep_going is given a constant value of Y.
        This is in order to start the loop cycle. In the cycle, the name is asked for and its followed by a conditional
        which rejects spaces and asked the user to try again, cycling back to the beggining. Lastly, if the name is accepted,
        the name is appended to the empty names list. Then, the keep_going variable is assigned user input which can break the
        loop if anything other than 'Y' is inserted. The names list is then returned."""
    
    # Use the list named names for this task
    # Keep in mind, a minimum of three names is needed
    # Add your code by replacing pass
    
    keep_going = "Y" #makes the initial condition for the while loop true so that it starts
    
    while keep_going == "Y": #while loop that accepts the initial condition and continous only if it remains Y from user input
        nombres = input("Please give me a name, no spaces please:" ) #variable in which to store the user input for the name
        if " " in nombres: #conditional in which there are spaces in the name, it will not be accepted
            print("I said no spaces")
            continue #cycles back to input
        else: #anything else will be accepted
            names.append(nombres) #appends the given names to the empty list
            keep_going = input("Continue? Y/N:" ) #will ask the user to continue
            
    return names #makes the list changes global to use in the main function or any other function

def lst_num():
    # Count names and add numbers into an empty list
    
    """In this function, the first thing that is done is a printout of how many names there are in the list using len op.
        This allows the user to retrieve a number of names rather than having to count them manually. Before the number
        input loop begins, the keep_going is given a constant value of Y to be able to start the loop set with that
        variable. In the loop, the user is asked to insert a number followed by a period for every name in the list
        in numerical order. A following conditional insures that if the input is not a digit and if it doesnt end with a
        period, it is rejected and asked for input again. If correct, the number is appended to the num list and the user
        is asked if they want to continue adding numbers. Anything other than a "Y" will break the loop. The num list is
        then returned."""
    
    #Add your code by replacing pass
    
    print("Amount of names are in the list:", len(names)) #after inserting the names, this line of code will read out the number of names to be able to work with task 2
    keep_going = "Y" #makes the initial condition for the while loop true so that it starts
    
    while keep_going == "Y": #while loop that accepts the initial condition and continous only if it remains Y from user input
        numeros = input("Please give me numbers one by one of how many names you inserted in (1.) form, numerical order:" ) #variable in which to store the user input
        if numeros != numeros.isdigit() and not numeros.endswith("."): # Conditional that will not accept any value that is not a digit and that doesnt end with a period
            print("Incorrect format, try again")
            continue #will have the user redo until they get it right
        else: #anything in the format will be accepted
            num.append(numeros) # add all the numbers to the empty numbers list.
            keep_going = input("Continue? Y/N:" ) #will ask user if they wanna continue
            
    return num #makes the list changes global to use in the main function and other functions

def alph_lst():
    # Sort the given names in the list and concatenate them with their number position ex) 1.Layne
    
    """In this function, it beginds by sorting the names list using the .sort operator. Next, it is followed by a
        nested loop which addresses the indexes (all names) in the names list. Range ensures it begins with the
        first index (0) and len ensures that it goes until the last name. Then, all indexes for the num list
        are addressed in the same manner. A conditional matches indexes from names to num for the same index
        (ex. 0 to 0). They are both added to each other, num and then name, made into a string, and appended to
        the alph list. Lastly, the alph list is returned."""
    
    # Add your code by replacing pass
    
    names.sort() # Sorts names by alphabetical order, replaces the original order in the same list
    for i in range(len(names)): # Index for the whole range in names, starting at 0 (using range) and stopping at the last name (using len) 
        for j in range(len(num)): # Index for the whole range in numbers, starting at 0 (using range) and stopping at the last name (using len)
            if i == j: # Matches index 0 of names to that of index 0 of numbers, and so forth
                alph.append(str(num[j] + names[i])) # appends the corresponding indexes as a string, and adds them to the alph list
    return alph # returns alph list to the main function to use


def main():
    #Print your lists here
    
    """ The purpose of this main function is to just print out the returned values of each function, that is, the
        lists."""
    
    #TODO: Add you own code here
    print(get_names()) #prints the result of the get_names function which is the names list
    print(lst_num()) #prints the result of the lst_num function which is the num list
    print(alph_lst()) #prints out the result of the alph_lst function which is the alph list
    
#DO NOT MOTIFY ANYTHING BELOW THIS LINE:
#_______________________________________
    
    
if __name__ == "__main__":
    main()