# 2120Final_Project

## Final Project for CSI2120: Sets Calculator

### Required Libaries to install to run program:

1. pip install streamlit
2. pip install matplotlib
3. pip install matplotlib-venn
4. on terminal type: streamlit run .\main.py

Overview: Sets Calculator is a program thaat runs on the framework Streamlit. It will take the user input of different kinds of sets
such as the following:

- Numbers ex. {1,2,3}
- Letters ex. {A,B,C}
- Words ex. {apples, kiwis, oranges}

Once atleast two sets have inputs the libary
matplotlib_venn & matplotlib.pyplot will generate the Venn Diagram

#### If 2 sets are inputted

| Union | Intersection | Cartesian Product | Difference |
| ----- | ------------ | ----------------- | ---------- |
| A ∪ B | A & B        | A X B             | A - B      |
| B ∪ A | B & A        | B X A             | B - A      |

#### If 3 sets are inputted

| Union     | Intersection | Cartesian Product | Difference |
| --------- | ------------ | ----------------- | ---------- |
| A ∪ B U C | A & B & C    | A X B             | A - B      |
|           |              | B X A             | B - A      |
|           |              | A X C             | A - C      |
|           |              | C X A             | C - A      |
|           |              | B X C             | B - C      |
|           |              | C X B             | C - B      |
