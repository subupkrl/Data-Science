import pandas as pd
data = {
    "Name": ["Ansh", "Sahil", "Ram"],
    "Age": [21, 20, 41],
    "City": ["Moradabad", "New Delhi", "Chennai"]
}
df = pd.DataFrame(data)
print(df)


import pandas as pd

names = ["Akshit", "Uday", "Sam"]
ages = [25, 30, 35]
cities = ["Gurugram", "New Delhi", "Chicago"]

df = pd.DataFrame({
    "Name": names,
    "Age": ages,
    "City": cities
})

print(df)


import pandas as pd

data = {"Name": ["Eve", "Jack", "Charlie", "Henry", "John"],
        "Age": [25, 30, 35, 40, 45],
        "City": ["NY", "LA", "SF", "Houston", "Seattle"]}
df = pd.DataFrame(data)

print(df.head(3))

print()

print(df.tail(2))

print(df.columns)

print(df.dtypes)

print(df.describe())

print(df["Name"])

print(df[["Name", "City"]])

print(df["City"].unique())

print(df[df["Age"] > 30])

print(df[(df["Age"] > 30) & (df["City"] == "SF")])

print(df[(df["Age"] > 30) | (df["City"] == "LA")])

print(df.iloc[0])

print(df.iloc[0, 2])

print(df.iloc[1:3])

df.set_index("Name", inplace=True)

# print(df.loc["Alice"])

import pandas as pd

data = {'Name': ['Eve', 'Jack', 'Charlie', 'Henry', 'John'],
        'Age': [25, 30, 35, 40, 45],
        'City': ['NY', 'LA', 'SF', 'Houston', 'Seattle']}
df = pd.DataFrame(data)
df

df.loc[df['Name'] == 'Jack', 'Age'] = 42

print(df)

df['City'] = ['Boston', 'Chicago', 'LA', 'Austin', 'Miami']
df

df.loc[df['City'] == 'LA', 'Age'] = 31
df

import pandas as pd

data = {'Name': ['Eve', 'Jack', 'Charlie', 'Henry', 'John'],
        'Age': [25, 30, 35, 40, 45],
        'City': ['NY', 'LA', 'SF', 'Houston', 'Seattle']}
df = pd.DataFrame(data)

print(df)

df = df.drop('City', axis=1)
print(df)

df = df.drop(2, axis=0) 
print(df)

df = df[df['Age'] != 35]
print(df)

df = pd.DataFrame(data)

# del df