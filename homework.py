file =  open('homework.txt','r')
print(file.read())
file.close()

file = open('homework.txt','r')
print("\n bye bye \n")
print(file.read(8))
file.close()