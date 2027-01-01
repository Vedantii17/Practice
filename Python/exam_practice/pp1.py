import numpy as np
import pandas as pd
import matplotlib.pyplt as plt

df=pd.read_csv("sales.csv")

# Calculate the mean, median, and standard deviation for quantity and unit_price using NumPy, 
# and store the results in a Pandas DataFrame to display a summary table.

# Create a new column total_amount = quantity * unit_price. Rank all orders by total_amount 
# (highest order gets rank 1) and display the top 5 orders sorted by rank.


# Group the dataset by category, calculate the average total_amount for each category, and 
# identify the category with the highest average total_amount.

# Create a scatter plot comparing unit_price (X-axis) vs total_amount (Y-axis) 
# with a grid, semi-transparent points (alpha), title, X-axis label, and Y-axis label.