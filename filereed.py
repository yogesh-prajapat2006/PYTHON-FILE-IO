# f=open("yogesh.txt")
# data=f.read()
# print(data)

# f.close()

# with acha methode hai close karne kibhi jarurat nhi hoti hai
with open("yogesh.txt") as f:
    print(f.read())
