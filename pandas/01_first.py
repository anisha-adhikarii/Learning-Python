import numpy as np
import pandas as pd

dict1 = {
    'name': ['Alice', 'Bob', 'Charlie', 'David', 'Edward'],
    'marks': [85, 86, 87, 88, 89],
    'city' : ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix']
}

df = pd.DataFrame(dict1)
# print(df)

df.to_csv('friends.csv') # Save the data in csv file
df.to_csv('friends_index_false.csv', index=False) # Save the data in csv file without index

