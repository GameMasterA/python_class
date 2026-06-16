file=open("today.py","w")
# print(file.name)
file.write("Hello World")
file.close()

file=open("today.py","w")
file.write("this is an overwrite")
print(file.name)
file.close()
