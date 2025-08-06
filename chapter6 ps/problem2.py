m1 = int(input("Enter marks of english: "))
m2 = int(input("Enter marks of math: "))
m3 = int(input("Enter marks of science: "))

#check for total percentage
total_pecentage = (100*(m1+m2+m3))/300

if(total_pecentage>=40 and m1>=33 and m2>=33 and m3>=33):
    print("You are pass", total_pecentage)
else:
    print("You are fail", total_pecentage)    

