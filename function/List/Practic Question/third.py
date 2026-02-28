#find the greatest and print its index

l = [12, 30,33,123,  45, 50]

largest = l[0]
index = 0

for i in range(len(l)):
      if l[i]> largest:
            largest = l[i]
            index = i

print(f"your Largest number is {largest} at index {index}")            