import numpy as np
import pandas as pd



data = pd.read_excel('data.xlsx', sheet_name='data') # Read the data from excel file
# print(data)

data.iloc[0, 0] = 100
# print(data)

data.to_excel('data.xlsx', sheet_name='data', index=False) # Save the data in excel file


# sheet_names = pd.ExcelFile('data.xlsx').sheet_names
# print("Available sheets:", sheet_names)
