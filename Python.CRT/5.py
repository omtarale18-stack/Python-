A =[1,2,3,4]
C = []
product = 1
for i in A:
    product *= i
for i in A:
    C.append(product // i)
print(C)