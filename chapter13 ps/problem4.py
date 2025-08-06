l = [2, 5, 3, 35, 70, 46, 30]

def main(n):
    if(n%5 == 0):
        return True
    return False

s = filter(main, l)
print(list(s))

