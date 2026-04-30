file =  open('homeworkfile handelingacessmode.txt','r')
print(file.read())
file.close()

file = open('homeworkfile handelingacessmode.txt','r')
print("\n keep going 2 more left \n")
print(file.read(56))
print(" still going")
file.close()