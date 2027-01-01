# # Assume sales.csv has columns: order_id, category, quantity, unit_price, discount_percent.

# import numpy as np
# import pandas as pd
# import matplotlib.pyplt as plt

# df=pd.read_csv("sales.csv")
# print(df.head())

# # Calculate the mean, median, and standard deviation for quantity and unit_price using NumPy, 
# # and store the results in a Pandas DataFrame to display a summary table.
# num_col=["quantity","unit_price"]
# stats={
#     "Mean":[np.mean(col)for col in num_col],
#     "Median":[np.median(col)for col in num_col],
#     "Std Dev":[np.std(col)for col in num_col]
# }
# stats_df=pd.DataFrame(stats,index=num_col)
# print(stats_df)

# # Create a new column total_amount = quantity * unit_price. Rank all orders by total_amount 
# # (highest order gets rank 1) and display the top 5 orders sorted by rank.
# df["total_amount"]=df["quantity"]*df["unit_price"]
# df["rank"]=df["total_amount"].rank(ascending=False,method="dense")
# top_5=df.sort_values(by="rank").head(5)
# print(top_5[["order_id", "category", "quantity", "unit_price", "total_amount", "rank"]])

# # Group the dataset by category, calculate the average total_amount for each category, and 
# # identify the category with the highest average total_amount.
# avg_cat=df.groupby("category")["total_amount"].mean()
# print("Total average by category:",avg_cat)
# top_cat=avg_cat.idxmax()
# top_val=avg_cat.values()
# print(top_cat,top_val)

# # Create a scatter plot comparing unit_price (X-axis) vs total_amount (Y-axis) 
# # with a grid, semi-transparent points (alpha), title, X-axis label, and Y-axis label.
# plt.scatter(df["unit_price"],df["total_amount"],colors=["red","blue"],alpha=0.6)
# plt.title("unit_price vs total_amount")
# plt.xlabel("unit_price")
# plt.ylabel("total_amount")
# plt.grid(True)
# plt.show()