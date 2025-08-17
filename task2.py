import numpy as np
arr= np.random.randint(-1000,1000,(5,5))
print(f"max value of each row= {np.max(arr,axis=1)}")
print(f"min value of each row= {np.min(arr,axis=1)}")