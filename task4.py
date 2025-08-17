import numpy as ny
array = ny.random.randint(1,20 ,(6,6))
flat=array.flatten()
max_count = 0
m_freq = ny.random.choice(flat)
for n in flat:
    count=ny.sum(flat == n)
    if count > max_count:
        max_count = count
        m_freq = n
print(array)
print(f"Most frequent number is {m_freq} and appeared {max_count} times")