import numpy as np
import matplotlib.pyplot as plt
# Parameters
num_bits = 20
fc = 5                  # carrier frequency
samples_per_bit = 100   # number of samples per bit
# Generate random bits
bits = np.random.randint(0, 2, num_bits)
# Group bits into pairs for QPSK
bit_pairs = bits.reshape(-1, 2)

# QPSK mapping dictionary
mapping = {
    (0, 0): (1, 1),
    (0, 1): (-1, 1),
    (1, 1): (-1, -1),
    (1, 0): (1, -1)
}

# Map bit pairs to I and Q components and repeat each for samples_per_bit
I, Q = [], []
for pair in bit_pairs:
    i_val, q_val = mapping[tuple(pair)]
    I += [i_val]*samples_per_bit
    Q += [q_val]*samples_per_bit

# Convert to NumPy arrays
I = np.array(I)
Q = np.array(Q)
# Time vector
t = np.arange(len(I)) / samples_per_bit
# Carrier signals
carrier_I = np.cos(2 * np.pi * fc * t)
carrier_Q = np.sin(2 * np.pi * fc * t)
# QPSK modulated signal
qpsk_signal = I*carrier_I - Q*carrier_Q
# Plotting
plt.figure(figsize=(10, 6))
# In-phase component
plt.subplot(3, 1, 1)
plt.plot(t, I, color='blue')
plt.title("In-phase (I)")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)

# Quadrature component
plt.subplot(3, 1, 2)
plt.plot(t, Q, color='green')
plt.title("Quadrature (Q)")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)
# QPSK signal
plt.subplot(3, 1, 3)
plt.plot(t, qpsk_signal, color='red')
plt.title("QPSK Signal")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)
plt.tight_layout()
plt.show()