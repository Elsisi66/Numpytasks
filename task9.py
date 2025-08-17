import numpy as ny
mat = ny.random.randint(1,101,(5,5))
print(mat)
maximum_n =ny.max(mat,axis=1)
for i in range(mat.shape[0]):
    for j in range(mat.shape[1]):
            if mat [i][j]==maximum_n[i]:
                mat[i][j]= 0
secnd_max = ny.max(mat,axis=1)
print(f"the second max number in each row is {secnd_max}")