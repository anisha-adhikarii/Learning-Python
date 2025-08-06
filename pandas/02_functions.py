import numpy as np
import pandas as pd

dict1 = {
    'name': ['Alice', 'Bob', 'Charlie', 'David', 'Edward'],
    'marks': [85, 86, 87, 88, 89],
    'city' : ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix']
}

df = pd.DataFrame(dict1)

print(df.head(2)) # Show the first 2 rows

print(df.tail(2)) # Show the last 2 rows

print(df.describe()) # Show the statistics of the data

