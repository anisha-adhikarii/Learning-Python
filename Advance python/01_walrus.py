if (n := len([1,2, 3, 4, 5])) > 3:
    print(f"List is too long ({n} elements, expected <= 3)")

#Dictionary merge

dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c':4} 
merged = dict1 | dict2
print(merged)   