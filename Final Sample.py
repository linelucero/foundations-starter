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
    """Doc string here"""
    # Use the list named names for this task
    #Keep in mind, a minimum of three names is needed
    # Add your code by replacing pass
    
    keep_going = "Y" #makes the initial condition for the while loop true so that it starts
    
    while keep_going == "Y": #while loop that accepts the initial condition and only if it remains Y from user input
        nombres = input("Please give me a name, no spaces please:" ) #variable in which to store the user input
        if " " in nombres: #conditional in which there are spaces in the name, it will not be accepted
            print("I said no spaces")
            continue #cycles back to input
        else: #anything else will be accepted
            names.append(nombres) #appends the given names to the empty list gloablly
            keep_going = input("Continue? Y/N:" ) #will ask the user to continue
            
    return names #makes the list changes global to use in the main function

def lst_num():
    # Count names and add numbers into an empty list
    """Doc string here"""
    #Add your code by replacing pass
    
    print("Amount of names are in the list:", len(names)) #after inserting the names, this line of code will read out the number of names to be able to work with task 2
    keep_going = "Y" #makes the initial condition for the while loop true so that it starts
    
    while keep_going == "Y": #while loop that accepts the initial condition and only if it remains Y from user input
        numeros = input("Please give me numbers one by one of how many names you inserted in (1.) form, numerical order:" ) #variable in which to store the user input
        if numeros != numeros.isdigit() and not numeros.endswith("."): # Conditional that will not accept any value that is not a digit and that doesnt end with a period
            print("Incorrect format, try again")
            continue #will have the user redo until they get it right
        else: #anything in the format will be accepted
            num.append(numeros) # add all the numbers to the empty numbers list.
            keep_going = input("Continue? Y/N:" ) #will ask user if they wanna continue
            
    return num #makes the list changes global to use in the main function

def alph_lst():
    # Sort the given names in the list and concatenate them with their number position ex) 1.Layne
    """Doc string here"""
    #Add your code by replacing pass
    names.sort() # Sorts names by alphabetical order
    for i in range(len(names)): # Index for the whole range in names, starting at 0 and stopping at the last name 
        for j in range(len(num)): # Index for the whole range in numbers, starting at 0 and stopping at the last name
            if i == j: # Matches index 0 of names to that of index 0 of numbers, and so forth
                alph.append(str(num[j] + names[i])) # appends the corresponding indexes as a string, and adds them to the alph list
    return alph # returns alph list to the main function to use


def main():
    """ Add Your DocString Here """
    
    #TODO: Add you own code here
    print(get_names()) #prints the result of the get_names function which is the names list
    print(lst_num()) #prints the result of the lst_num function which is the num list
    print(alph_lst())
#DO NOT MOTIFY ANYTHING BELOW THIS LINE:
#_______________________________________
    
    
if __name__ == "__main__":
    main()