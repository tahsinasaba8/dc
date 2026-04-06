import numpy as np
import matplotlib.pyplot as plt

# Generate random binary data
data = np.random.randint(0, 2, 20)
print("Original Data:", data)
# Group bits into pairs for QPSK
pairs = data.reshape(-1, 2)
# QPSK mapping dictionary
map_dict = {
    (0, 0): (1, 1),
    (0, 1): (-1, 1),
    (1, 1): (-1, -1),
    (1, 0): (1, -1)
}
# Map bit pairs to QPSK symbols
symbols = np.array([map_dict[tuple(p)] for p in pairs])
I, Q = symbols[:, 0], symbols[:, 1]
# Time vector for one symbol
t = np.linspace(0, 1, 100)
fc = 5  # carrier frequency
# QPSK modulated signal
signal = np.concatenate([
    I[i]*np.cos(2*np.pi*fc*t) + Q[i]*np.sin(2*np.pi*fc*t)
    for i in range(len(I))
])
# Demodulation
demod = []
for i_val, q_val in zip(I, Q):
    if i_val > 0 and q_val > 0:
        demod += [0, 0]
    elif i_val < 0 and q_val > 0:
        demod += [0, 1]
    elif i_val < 0 and q_val < 0:
        demod += [1, 1]
    else:
        demod += [1, 0]
demod = np.array(demod)
print("Demodulated Data:", demod)

# Plotting
plt.figure(figsize=(12, 8))
# Original binary signal
plt.subplot(2, 2, 1)
plt.step(range(len(data)), data, where='mid')
plt.title("Original Binary Signal")
plt.xlabel("Bit Index")
plt.ylabel("Amplitude")
plt.ylim(-0.5, 1.5)
plt.grid()
# QPSK modulated signal
plt.subplot(2, 2, 2)
plt.plot(signal)
plt.title("QPSK Modulated Signal")
plt.xlabel("Time")
plt.ylabel("Amplitude")
plt.grid()
# Demodulated signal
plt.subplot(2, 2, 3)
plt.step(range(len(demod)), demod, where='mid')
plt.title("Demodulated Signal")
plt.xlabel("Bit Index")
plt.ylabel("Amplitude")
plt.ylim(-0.5, 1.5)
plt.grid()
# QPSK Constellation
plt.subplot(2, 2, 4)
plt.scatter(I, Q)
plt.title("QPSK Constellation")
plt.xlabel("In-phase (I)")
plt.ylabel("Quadrature (Q)")
plt.axhline(0, color='k')
plt.axvline(0, color='k')
plt.grid()
plt.tight_layout()
plt.show()