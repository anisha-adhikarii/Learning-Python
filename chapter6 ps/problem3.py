# spam = ["Make a lot of money", "buy now", "subscribe this", "click this"]

# text = input("Enter the text: ")
# if text in spam:
#     print("This text is spam")

# else:
#     print("This text is not spam")    

p1 = "Make a lot of money"
p2 = "buy now"
p3 = "subscribe this"
p4 = "click this"

text = input("Enter the text: ")

if((p1 in text) or (p2 in text) or (p3 in text) or (p4 in text)):
    print("This text is spam")

else:
    print("This text is not spam")    