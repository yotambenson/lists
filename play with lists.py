L = [3, 4, 4, 2, 3, 7, 9, 6, 1]
print("original list",L)

count = 0
for i in L:
    count += 1
avg = count/len(L)
print("sum = ", count)
print("average = ", avg)
L.sort()
print("smallest element is ", L[0])
print("largest element is ", L[-1])
