# Case Study 1: IT Company Employee Performance (employees.csv) — 25 Marks
# It has the following columns:
# emp_id, name, department, experience_years, salary, bonus, performance_score
import numpy as np
import pandas as pd
import matplotlib.pyplt as plt

df=pd.read_csv("employees.csv")
# NumPy Array Extraction (2 M):

# Extract the salary and bonus columns as NumPy arrays. Display the first 5 elements and the 
# shape of both arrays.
column1=["salary","bonus"]
arr=df[column1].to_numpy()
print("Five elements:",arr[:5])
print(arr.shape)

# Missing Value Detection (3 M):

# Detect and display the count of missing (NaN) values in salary and bonus. Also display all 
# rows where either salary or bonus is missing.
miss=df[column1].isnull.sum()
print("Count of missing values:",miss)
print("Rows with missing value:")
print(df[df[column1].isnull()])


# Fill Missing Values (3 M):

# Fill all missing values in the bonus column using the median of bonus. Verify and 
# print that bonus now has 0 missing values.
bonus_miss=d

# Filtering & Counting (3 M):

# Filter all employees who have experience_years >= 3 and performance_score > 75. 
# Display the filtered records and count how many qualifying employees belong to each department.

# NumPy Statistical Summary (4 M):

# Using NumPy, calculate the mean, median, and standard deviation for salary, bonus, 
# and experience_years. Store the results in a Pandas DataFrame and display the summary table.

# Derived Column, Ranking & Group Analysis (5 M):

# Create a new column total_compensation = salary + bonus.

# Rank all employees by total_compensation (highest gets rank 1, no gaps for ties) and 
# display the top 5 employees sorted by rank.

# Group the dataset by department, calculate the average total_compensation for each department, 
# and print the name of the department with the highest average total_compensation.

# Visualization with Matplotlib (5 M):

# (a) Create a bar graph comparing the average total_compensation of each department. 
# Use different colors for each bar, and add a suitable title, X-axis label, and Y-axis label.

# (b) Create a scatter plot showing experience_years (X-axis) vs salary (Y-axis)
#  with semi-transparent points (alpha), a grid, title, X-axis label, and Y-axis label.