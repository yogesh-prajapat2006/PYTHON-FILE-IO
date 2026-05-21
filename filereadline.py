f=open("yogesh.txt")
# line=f.readlines()   # ye list return karega 
# print(line,type(line))

# line1=f.readline()   #ye string return karega 
# print(line1,type(line1))

# line2=f.readline()
# print(line2,type(line2))

# line3=f.readline()
# print(line3,type(line3))

# line4=f.readline()
# print(line4,type(line4))

# abek sath 
line =f.readline()
while(line!=""):
    print(line)
    line=f.readline()


f.close()
