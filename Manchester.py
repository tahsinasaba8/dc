import numpy as np
import matplotlib.pyplot as plt

N = 10
n = np.array([0, 0, 1, 0, 0, 0, 0, 0, 0, 1])
print("Binary Data: n =", n)

# Binary to Manchester Conversion
nnn = []
for m in range(N):
    if n[m] == 1:
        nnn.extend([1, -1])
    else:
        nnn.extend([-1, 1])
nnn = np.array(nnn)
print("Mapped: nnn =", nnn)

# Manchester Coding Pulse Shaping
t = np.arange(0, N, 0.001)
y = np.zeros(len(t))
i = 0
l = 0.5

for j, tj in enumerate(t):
    if i >= len(nnn):
        break
    if tj <= l:
        y[j] = nnn[i]
    else:
        y[j] = nnn[i]
        i += 1
        l += 0.5
        if i >= len(nnn):
            break

plt.plot(t, y, linewidth=2)
plt.axis([0, N, -1.5, 1.5])
plt.grid(True)
plt.title("Manchester Coding")
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.show()