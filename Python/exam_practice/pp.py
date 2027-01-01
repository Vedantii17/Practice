# Student Exam Performance (students.csv)
# Assume students.csv has columns: student_id, name, department, maths_score, python_score, attendance.

# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt

# NumPy Array Extraction (2 M): 
# Extract the python_score column as a NumPy array. Display the first 5 elements and its shape.
# df=pd.read_csv("students.csv")
# print(df.head())
# score=df("python_score").to_num()
# print(score[:5])
# print(score.shape)


# Missing Value Detection (5 M): Detect and display the count of missing (NaN) values
# in maths_score and python_score, and display the rows containing missing values.
# print("Missing Values:")
# print(df[["python_score"]].isnull().sum())
# print("Rows with missing values")
# print(df[df["python_score"]isnull()])

# Fill Missing Values (5 M): Fill any missing values in python_score with the median of that column. 
# Verify that no missing values remain in python_score.
# mid=df["python_score"].median()
# df["python_score"]=df["python_score"].fillna(mid)
# print("Median :",mid)
# print("Missing values:",df["python_score"].isnull().sum())


# Filtering & Counting (5 M): Filter all students where python_score > 75 and attendance >= 80.
# python=df[(df["python_score"]>75) & (df["attendance"]>=80)]
# print(python)

#  Display the filtered records and count how many qualifying students belong to each department.
# print("Qualifying student beloning to each department:")
# print(df["python_score"].value_counts())

# Bar Graph (8 M): Calculate the average python_score for each department using Pandas and create a 
# bar graph using Matplotlib with different colors for each department, a suitable title, X-axis label, and Y-axis label.
# dep_avg=df.groupby("python")["python_score"].mean()

# colors=plt.cm.tab10(range(len(dep_avg)))
# plt.bar(dep_avg.index,dep_avg.values,color=colors)
# plt.title("Average department score")
# plt.xlabel("Department")
# plt.ylabel("Average Python Score")
# plt.grid(True)
# plt.show()
