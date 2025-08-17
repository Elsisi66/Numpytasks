import numpy as ny
mat = ny.random.randint(0,101,(4,4))
print(mat)
for i in range(mat.shape[0]):
    for j in range(mat.shape[1]):
        if mat[i][j] % 2 == 0:
            mat[i][j] = 0
print(f"the new matrix after sorting the even numbers {mat}")