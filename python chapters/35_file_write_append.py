'''
st = "hi you are amazing"

f = open("myfile.txt", "w")
f.write(st)
f.close()
'''

st = "hi you are amazing\n"

f = open("myfile.txt", "a")
f.write(st)
f.close()