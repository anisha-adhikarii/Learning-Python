words = ["donkey", "bad", "idiot"]

with open("example.txt") as f:
    content = f.read()
    print(content)

for word in words:
    content = content.replace(word , "#" * len(word))

with open("example.txt", "w")as f:
    f.write(content)