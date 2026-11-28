
import pandas as pd

n = int(input("Enter number of records: "))

data = []

for i in range(n):
    category, value = input().split()

    if value == "NA":
        value = None
    else:
        value = float(value)

    data.append([category, value])

df = pd.DataFrame(data, columns=["Category", "Value"])

df["Value"] = pd.to_numeric(df["Value"])

missing = df["Value"].isnull().sum()

category_mean = df.groupby("Category")["Value"].transform("mean")

df["Value"] = df["Value"].fillna(category_mean)

print("Missing values filled:", missing)

print("Category Averages:")

averages = df.groupby("Category")["Value"].mean().sort_index()

for category, average in averages.items():
    print(category, "{:.2f}".format(average))

df.to_csv("cleaned_data.csv", index=False)

print("Cleaned data saved successfully.")
