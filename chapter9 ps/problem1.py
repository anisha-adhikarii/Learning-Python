with open("poems.txt") as f:
    data = f.read()
    print(data)

    if ("twinkle" in data):
        print("Twinkle is present")
    else:
        print("Twinkle is not present")    