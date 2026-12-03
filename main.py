#Pseudocode for sets asking users for all elements in set, determining whether sets are a proper set of each other 
#and drawing a venn diagram of the sets 
import math

def set_elements():
    #Prompt user for how many sets they want to create
    number_sets = input("How many sets do you want to create? (Can choose to create either 2 or3 sets): ")
    number_sets = int(number_sets)

    if number_sets == 2:
        #If the user picks to input 2 sets, prompt user for elements of the first set
        #Prompt user for elements of the first set
        setA = input("Enter the elements of the first set separated by commas: ")
        setA = {(item.strip()) for item in setA.split(",")}
        print("The elements of the first set (set A) are: ", setA)
    
        #Prompt users for elements of the second set
        setB = input("Enter the elements of the second set separated by commas: ")
        setB = {(item.strip()) for item in setB.split(",")}
        print("The elements of the second set (set B) are: ", setB)

        #If user picks to input 3 sets, prompt user for elements of the third set
    elif number_sets == 3:
        #Prompt user for elements of the first set
        setA = input("Enter the elements of the first set separated by commas: ")
        setA = {(item.strip()) for item in setA.split(",")}
        print("The elements of the first set (set A) are: ", setA)
    
        #Prompt users for elements of the second set
        setB = input("Enter the elements of the second set separated by commas: ")
        setB = {(item.strip()) for item in setB.split(",")}
        print("The elements of the second set (set B) are: ", setB)

        setC = input("Enter the elements of the third set separated by commas: ")
        setC = {(item.strip()) for item in setC.split(",")}
        print("The elements of the third set (set C) are: ", setC)

        #Check if the user input is valid, and prompts user to try again if it isn't valid
    elif number_sets < 2 or number_sets > 3:
        print("You can only create either 2 or 3 sets. Please try again.")
        set_elements()
set_elements()