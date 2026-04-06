import numpy as np
import matplotlib.pyplot as plt
N = 10
n = np.array([1, 1, 0, 1, 1, 0, 0, 1, 1, 1])
print("Binary Data: n =", n)
t = np.arange(0, N, 0.001)
y = np.zeros(len(t))
i = 0
a = 0.0
b = 0.5
for j, tj in enumerate(t):
    if i >= N:
        break
    if a <= tj <= b:
        y[j] = n[i]
    elif b < tj <= (i + 1):
        y[j] = 0
    else:
        i += 1
        if i < N:
            a += 1
            b += 1
            y[j] = n[i] if a <= tj <= b else 0
plt.plot(t, y, linewidth=2)
plt.axis([0, N, -1.5, 1.5])
plt.grid(True)
plt.title("Unipolar Return-to-Zero (RZ) Signaling")
plt.show()