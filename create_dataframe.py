import pandas as pd

# Create a DataFrame from a dictionary.
# Each dictionary key becomes a column, and each list provides its values.
data = {
    "Name": ["Asha", "Ravi", "Mina"],
    "Age": [25, 30, 28],
    "City": ["Delhi", "Mumbai", "Chennai"],
}

df = pd.DataFrame(data)

# Display the DataFrame.
print(df)
