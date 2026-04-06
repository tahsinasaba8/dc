import numpy as np
import matplotlib.pyplot as plt

# Parameters
fs = 1000
t = 1
fc = 20
fm = 2
duty = 20

# Time vector
n = np.arange(0, t, 1/fs)

# Message signal
m = np.sin(2 * np.pi * fm * n)

# Pulse parameters
period_samp = int(len(n) / fc)
ind = np.arange(0, len(n), period_samp)
on_samp = int(np.ceil(period_samp * duty / 100))

# Carrier 
carrier = np.zeros(len(n))
for i in ind:
    carrier[i:i+on_samp] = 1

# PAM signal 
pam = np.zeros(len(n))

for i in ind:
    start = i
    end = min(i + on_samp, len(n))
    pam[start:end] = m[start]   

# Plot
plt.figure(figsize=(10,8))

plt.subplot(3,1,1)
plt.plot(n, carrier)
plt.title("Carrier Pulse")
plt.ylim([-0.2,1.2])

plt.subplot(3,1,2)
plt.plot(n, m)
plt.title("Message Signal")

plt.subplot(3,1,3)
plt.plot(n, pam)
plt.title("PAM Signal")

plt.tight_layout()
plt.show()