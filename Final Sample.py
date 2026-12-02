# Aline Valenzuela-Lucero
# CSC 110 - 01
# 11/28/2026
#---------------------------------------------------------------------------------------------------------------------------------------------------------------------
# DO NOT EDIT
names = []
num = []
alph = []
# end

def get_names():
    # User name input
    """Doc string here"""
    # Add your code by replacing pass
    
    keep_going = "Y"
    while keep_going == "Y":
        nombres = input("Please give me a name, no spaces please:" )
        if " " in nombres:
            print("I said no spaces")
            continue
        else:
            names.append(nombres)
            keep_going = input("Continue? Y/N:" )
    return names

def lst_num():
    # Count names and add numbers into an empty list
    """Doc string here"""
    #Add your code by replacing pass
    pass

def alph_lst():
    # Sort the given names in the list and concatenate them with their number position ex) 1.Layne
    """Doc string here"""
    #Add your code by replacing pass



def main():
    """ Add Your DocString Here """
    
    #TODO: Add you own code here
    print(get_names())
 
#DO NOT MOTIFY ANYTHING BELOW THIS LINE:
#_______________________________________
    
    
if __name__ == "__main__":
    main()