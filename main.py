import streamlit as st
from matplotlib_venn import venn2, venn3
import matplotlib.pyplot as plt

# Sidebar inputs for sets
st.title("Sets Calculator")
st.sidebar.header("Input Sets")
set_a = set(st.sidebar.text_area("Set A (comma-separated):").split(","))
set_b = set(st.sidebar.text_area("Set B (comma-separated):").split(","))
set_c = st.sidebar.text_area("Set C (optional, comma-separated):", "").split(",")
# add add button and remove button for future sets
# TO DO: WRITE THIS CODE

# if st.sidebar.button("Add New Set"):

# Generate Venn diagram
fig, ax = plt.subplots()
if set_c and any(set_c):
    venn3([set_a, set_b, set(set_c)], ('Set A', 'Set B', 'Set C'), ax=ax)
else:
    venn2([set_a, set_b], ('Set A', 'Set B'), ax=ax)

# remove numbers from the diagram not set A, B, or C 
# TO DO: WRITE THIS CODE 


union = set_a | set_b | set(set_c) if set_c and any(set_c) else set_a | set_b
intersection = set_a & set_b & set(set_c) if set_c and any(set_c) else set_a & set_b
difference = set_a - set_b - set(set_c) if set_c and any(set_c) else set_a - set_b
st.write("Union:", union)
st.write("Intersection:", intersection)
st.write("Difference:", difference)
st.write("Proper subset of A and B:", set_a < set_b)
st.write("Proper subset of B and A:", set_b < set_a)

# Display the diagram
st.pyplot(fig)

with st.bottom:
    st.write("CSI 2120 - Final Project Joannie Texta-Romero & Minh-Minh Neang")












































#Pseudocode for sets asking users for all elements in set, determining whether sets are a proper set of each other 
#and drawing a venn diagram of the sets 
# import math

# def set_elements():
#     #Prompt user for how many sets they want to create
#     number_sets = input("How many sets do you want to create? (Can choose to create either 2 or3 sets): ")
#     number_sets = int(number_sets)

#     if number_sets == 2:
#         #If the user picks to input 2 sets, prompt user for elements of the first set
#         #Prompt user for elements of the first set
#         setA = input("Enter the elements of the first set separated by commas: ")
#         setA = {(item.strip()) for item in setA.split(",")}
#         print("The elements of the first set (set A) are: ", setA)
    
#         #Prompt users for elements of the second set
#         setB = input("Enter the elements of the second set separated by commas: ")
#         setB = {(item.strip()) for item in setB.split(",")}
#         print("The elements of the second set (set B) are: ", setB)

#         #If user picks to input 3 sets, prompt user for elements of the third set
#     elif number_sets == 3:
#         #Prompt user for elements of the first set
#         setA = input("Enter the elements of the first set separated by commas: ")
#         setA = {(item.strip()) for item in setA.split(",")}
#         print("The elements of the first set (set A) are: ", setA)
    
#         #Prompt users for elements of the second set
#         setB = input("Enter the elements of the second set separated by commas: ")
#         setB = {(item.strip()) for item in setB.split(",")}
#         print("The elements of the second set (set B) are: ", setB)

#         setC = input("Enter the elements of the third set separated by commas: ")
#         setC = {(item.strip()) for item in setC.split(",")}
#         print("The elements of the third set (set C) are: ", setC)

#         #Check if the user input is valid, and prompts user to try again if it isn't valid
#     elif number_sets < 2 or number_sets > 3:
#         print("You can only create either 2 or 3 sets. Please try again.")
#         set_elements()
# set_elements()

