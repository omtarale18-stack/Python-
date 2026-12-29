A = [1, 2 , 3, 4, 5]
k = 2

k = k % len(A)
A = A[-k:] + A[:-k]
print(A)