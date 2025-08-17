import numpy as np
mat = np.random.randint(1,20,(4,4))
print(mat)
print(f"the sum of each row is {np.sum(mat,axis=1)}")