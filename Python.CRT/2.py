A = [0, 1, 0, 3, 12]
for i in A:
    if i == 0:
        A.remove(i)
        A.append(i)
print(A)