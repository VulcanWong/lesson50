file1 = open('codingal.txt','r')
file2 = open('codingalUpdate.txt','w')
for line in file1.readlines():
    if not (line.startswith('codingal')):
        print(line)
file1.close()
file2.close()
