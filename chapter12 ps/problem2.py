'''
l = [1, 5, 34, 32, 78, 90, 56]

for index, item in enumerate(l):
    if index == 0:
        continue
    elif index % 2 == 0:
        print(item)
'''
l = [1, 5, 34, 32, 78, 90, 56]

for index, item in enumerate(l):
    if index == 2 or index == 4 or index == 6:
        print(item)