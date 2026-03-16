import numpy as np
# Create a simple 10x10 symmetric matrix
Q = np.random.uniform(-1, 1, (10, 10))
Q = (Q + Q.T) / 2 
np.save("test_matrix.npy", Q)