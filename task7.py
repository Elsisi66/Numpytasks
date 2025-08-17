import numpy as ny
mat = ny.random.randint(0,21,(3,3))
print(mat)
mean_value=ny.mean(mat,axis=1)
for i in range(mat.shape[0]):
    for j in range(mat.shape[1]):
            mat[i][j] -= mean_value[i]
print(mat) 