import numpy as np
import matplotlib.pyplot as plt
# Parameters
num_bits = 20
samples_per_bit = 100
A = 5  
bits = np.random.randint(0, 2, num_bits)

symbols = np.where(bits == 1, A, -A)
pam_signal = np.repeat(symbols, samples_per_bit)

t = np.arange(len(pam_signal)) / samples_per_bit
noise = np.random.normal(0, 1, len(pam_signal))
received_signal = pam_signal + noise
sample_idx = np.arange(samples_per_bit//2, len(received_signal), samples_per_bit)
samples = received_signal[sample_idx]

recovered_bits = (samples > 0).astype(int)

demod_symbols = np.where(recovered_bits == 1, A, -A)
demod_signal = np.repeat(demod_symbols, samples_per_bit)

plt.figure(figsize=(10, 8))

plt.subplot(4, 1, 1)
plt.step(range(len(bits)), bits, where='post')
plt.title("Original Bits")
plt.xlabel("Bit Index")
plt.ylabel("Bit Value")
plt.grid(True)
# PAM Modulated signal
plt.subplot(4, 1, 2)
plt.plot(t, pam_signal, color='blue')
plt.title("PAM Modulated Signal")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)

plt.subplot(4, 1, 3)
plt.plot(t, received_signal, label='Received Signal', color='green')
plt.scatter(sample_idx / samples_per_bit, samples, color='red', label='Sampling Points')
plt.title("Received Signal (with Sampling Points)")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)
# Demodulated signal
plt.subplot(4, 1, 4)
plt.plot(t, demod_signal, color='purple')
plt.title("Demodulated Signal")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)

plt.tight_layout()
plt.show()
# Print original and recovered bits
print("Original bits:", bits)
print("Recovered bits:", recovered_bits)