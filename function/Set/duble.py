a ={1,2,3,4,5}
b= {4,5,6,7,8}

s = a.union(b) #a|b
print(s)

s = a.intersection(b)  #a&b
print(s)

s = a.difference(b) #a-b
print(s)

s = a.symmetric_difference(b)  #a^b
print(s)