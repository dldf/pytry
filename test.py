import random
import numpy as np

x = random.randint(1, 100)
print(x)

for i in range(5):
    x = random.randint(1, 10) # 1 to 10, inclusive
    print("Random number: " + str(x))

a = np.random.randint(1, 100, size=10)
print(a)