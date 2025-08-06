import numpy as np
import pandas as pd

anisha = pd.read_csv('anisha.csv')
# print(anisha)

# print(anisha['speed']) # Print the column 'speed'

# print(anisha['speed'][0]) # Print the first element of the column 'speed'

# print(anisha['speed'][0] == 48) # Check if the first element of the column 'speed' is 48

a = anisha['speed'][0] = 48 # Change the first element of the column 'speed' to 48
print(a)

anisha.to_csv('anisha.csv') # Save the data in csv file


anisha.index = ['first', 'second', 'third', 'fourth', 'fifth']

print(anisha) # Print the data with changed index