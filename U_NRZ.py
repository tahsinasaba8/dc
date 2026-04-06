import numpy as np
import matplotlib.pyplot as plt
N = 10
n = np.array([0, 1, 1, 0, 0, 0, 1, 0, 1, 0])
print("Binary Data: n =", n)
nn = np.where(n == 1, 1, 0)
t = np.arange(0, N, 0.001)
y = np.array([nn[min(int(tj), N-1)] for tj in t])
plt.plot(t, y, linewidth=2)
plt.axis([0, N, -1.5, 1.5])
plt.grid(True)
plt.title("Unipolar NZR Signaling")
plt.show()