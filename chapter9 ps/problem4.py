word = "donkey"

with open("example.txt") as f:
    content = f.read()
    print(content)
contentNew = content.replace("donkey", "####")

with open("example.txt", "w")as f:
    f.write(contentNew)