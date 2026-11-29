import pandas as pd

# Create a small DataFrame to use in the examples.
data = {
    "Name": ["Asha", "Ravi", "Mina"],
    "Age": [25, 30, 28],
    "City": ["Delhi", "Mumbai", "Chennai"],
}

df = pd.DataFrame(data)

# Select one column. This returns a Series.
print("Names:")
print(df["Name"])

# Select more than one column. This returns a DataFrame.
print("\nNames and ages:")
print(df[["Name", "Age"]])

# Select a row by its index label.
print("\nFirst row (index label 0):")
print(df.loc[0])

# Select a row by its position (the second row is position 1).
print("\nSecond row (position 1):")
print(df.iloc[1])
