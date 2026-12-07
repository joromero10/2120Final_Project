import streamlit as st
from matplotlib_venn import venn2, venn3
import matplotlib.pyplot as plt

#  CSS for the website
st.markdown("""
<style>

/* Main page */
.stApp {
    background-color: #13293D;
    color: white;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #183652;
}

/* Title */
h1 {
    color: #E8F1F2 !important;
    text-align: center;
}

/* Headers */
h2, h3 {
    color: #679CD0 !important;
}

/* Regular text */
p, label {
    color: white;
}

/* Make sidebar text boxes dark with white text so they work in both light and dark mode */
textarea {
    background-color: #13293D !important;
    color: white !important;
}


/* Metrics */
[data-testid="metric-container"] {
    background-color: #183652;
    border-radius: 10px;
    padding: 10px;
}

</style>
""", unsafe_allow_html=True)


st.title("Sets Calculator")
st.write("Enter a set of numbers, chars, or words to appear on the Venn diagram. You can enter either 2 or 3 sets.")

# Side Bar 
st.sidebar.header("Input Sets: (ALL MUST BE COMMA-SEPERATED)")
set_1 = {
    item.strip()
    for item in st.sidebar.text_area("Set 1:").split(",")
    if item.strip()
}

set_2 = {
    item.strip()
    for item in st.sidebar.text_area("Set 2:").split(",")
    if item.strip()
}

set_3 = {
    item.strip()
    for item in st.sidebar.text_area("Set 3 (optional):", "").split(",")
    if item.strip()
}

#  Error handler if sets 1 & 2 are empty
if not set_1 or not set_2:
    st.warning("🖋️ Please enter an input in the set 1 or 2 fields to get started.")
    st.stop()


# Generate Venn diagram

fig, ax = plt.subplots() # creates the figure and axes

# Load set 3 venn diagram if it's inputted 

if set_3:
   v = venn3([set_1, set_2, set(set_3)], ('Set 1', 'Set 2', 'Set 3'), ax=ax) # creating a three-set venn diagram and storing the result
else:
    v = venn2([set_1, set_2], ('Set 1', 'Set 2'), ax=ax)
for text in v.subset_labels:
    if text:
        text.set_text('')

# Display the diagram

st.pyplot(fig)

# Operations of union, intersection and cartesian product. 

union = set_1 | set_2 | set(set_3) if set_3 and any(set_3) else set_1 | set_2
intersection = set_1 & set_2 & set(set_3) if set_3 and any(set_3) else set_1 & set_2
cartesian_product_a_b = {(a, b) for a in sorted(set_1) for b in sorted(set_2)}
cartesian_product_b_a = {(a, b) for a in sorted(set_2) for b in sorted(set_1)}
if set_3:
    cartesian_product_a_c =  {(a, b) for a in sorted(set_1) for b in sorted(set_3)}
    cartesian_product_c_a =  {(a, b) for a in sorted(set_3) for b in sorted(set_1)}
    cartesian_product_b_c =  {(a, b) for a in sorted(set_2) for b in sorted(set_3)}
    cartesian_product_c_b =  {(a, b) for a in sorted(set_3) for b in sorted(set_2)}
difference_a_b = set_1 - set_2
difference_b_a = set_2 - set_1
if set_3:
    difference_a_c = set_1 - set_3
    difference_c_a = set_3 - set_1
    difference_b_c = set_2 - set_3
    difference_c_b = set_3 - set_2



# Print the results of the operations

st.header("Set theory analysis report:")
# length of set
col1, col2, col3 = st.columns(3)
col1.metric("Set 1 Length", len(set_1))
col2.metric("Set 2 Length", len(set_2))
if set_3:
    col3.metric("Set 3 Length", len(set(set_3)))

st.subheader("Union")
st.info(f"{sorted(union)}")
if intersection:
    st.subheader("Intersection")
    st.info(f"{intersection}")
else:
    st.subheader("Intersection")
    st.info(f"No Intersection")
    
st.subheader("Proper subset of 1 and 2")
st.info(f"{set_1 < set_2}")
st.subheader("Proper subset of 2 and 1")
st.info(f"{set_2 < set_1}")
if set_3:
    st.subheader("Proper subset of 1 and 3")
    st.success(f"{set_1 < set(set_3)}")
    st.subheader("Proper subset of 2 and 3")
    st.success(f"{set_2 < set(set_3)}")

st.subheader("Cartesian product 1 x 2 ")
st.info(f" {cartesian_product_a_b}")
st.subheader("Cartesian product 2 x 1 ")
st.info(f"{cartesian_product_b_a}" )

if set_3:
    st.subheader("Cartesian product 1 x 3 ")
    st.success(f"{cartesian_product_a_c}")
    st.subheader("Cartesian product 3 x 1 ")
    st.success(f"{cartesian_product_c_a}" )
    st.subheader("Cartesian product 2 x 3 ")
    st.success(f"{cartesian_product_b_c}")
    st.subheader("Cartesian product 3 x 2 ")
    st.success(f"{cartesian_product_c_b}")

st.subheader("Difference: Set 1 − Set 2")

if difference_a_b:
    st.info(f"{sorted(difference_a_b)}")
else:
    st.info("No difference")

st.subheader("Difference: Set 2 − Set 1")

if difference_b_a:
    st.info(f"{sorted(difference_b_a)}")
else:
    st.info("No difference")
if set_3:
    st.subheader("Difference: Set 1 − Set 3")
    st.info(
        sorted(difference_a_c)
        if difference_a_c
        else "No difference"
    )

    st.subheader("Difference: Set 3 − Set 1")
    st.info(
        sorted(difference_c_a)
        if difference_c_a
        else "No difference"
    )






# Credits 

with st.divider():
    st.caption("CSI 2120 - Final Project Joannie Texta-Romero & Minh-Minh Neang")














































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