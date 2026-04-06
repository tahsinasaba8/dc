import numpy as np
import matplotlib.pyplot as plt
# Number of bits
N = 10
n = np.array([0,0,1,1,0,0,0,1,1,1])
print("Binary Data n =", n)
# Bipolar conversion 
nn = np.zeros(N)
f = 1
for m in range(N):
    if n[m] == 1:
        nn[m] = f
        f = -f
    else:
        nn[m] = 0
print("Bipolar Data nn =", nn)
points_per_bit = 100
t = np.linspace(0, N, N*points_per_bit)
y = np.zeros_like(t)
for i in range(N):
    start_idx = i*points_per_bit
    mid_idx = start_idx + points_per_bit//2  
    end_idx = start_idx + points_per_bit     
    y[start_idx:mid_idx] = nn[i]            
    y[mid_idx:end_idx] = 0                   
plt.figure(figsize=(10, 3))
plt.plot(t, y, linewidth=2)
plt.title("Bipolar Return-to-Zero (BRZ) Signaling")
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.axis([0, N, -1.5, 1.5])
plt.grid(True)
plt.show()