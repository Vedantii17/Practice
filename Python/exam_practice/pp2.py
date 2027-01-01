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

