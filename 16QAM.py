import numpy as np
import matplotlib.pyplot as plt
# Number of symbols
N = 200
# 1. Generate random bits (4 bits per symbol)
bits = np.random.randint(0, 2, N*4)

# 2. Group bits into 4-bit symbols
bit_groups = bits.reshape((N, 4))
# 3. Gray-coded 16-QAM mapping
mapping = {
    (0,0): -3,
    (0,1): -1,
    (1,1): 1,
    (1,0): 3
}

# 4. Map bits to I and Q components
I = np.array([mapping[tuple(b[:2])] for b in bit_groups])
Q = np.array([mapping[tuple(b[2:])] for b in bit_groups])
# 5. Combine I and Q into complex symbols
qam_signal = I + 1j * Q
# 6. Symbol indices for plotting
t = np.arange(N)
# 7. Plotting
plt.figure(figsize=(12, 5))
# a) In-phase and Quadrature components vs symbol index
plt.subplot(1, 2, 1)
plt.plot(t, np.real(qam_signal), label='In-phase (I)')
plt.plot(t, np.imag(qam_signal), label='Quadrature (Q)')
plt.title("16-QAM Modulated Signal")
plt.xlabel("Symbol Index")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)
# b) Constellation diagram
plt.subplot(1, 2, 2)
plt.scatter(np.real(qam_signal), np.imag(qam_signal))
plt.title("16-QAM Constellation Diagram")
plt.xlabel("In-phase (I)")
plt.ylabel("Quadrature (Q)")
plt.xticks([-3, -1, 1, 3])
plt.yticks([-3, -1, 1, 3])
plt.grid(True)
plt.axis('equal')
plt.tight_layout()
plt.show()