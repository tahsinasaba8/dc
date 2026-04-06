import numpy as np
import matplotlib.pyplot as plt

# 1. Original signal
t = np.linspace(0, 1, 200)
x = np.sin(2 * np.pi * 5 * t)

# 2. DPCM parameters
step_size = 0.2

# 3. Initialize arrays
predicted = np.zeros_like(x)
error = np.zeros_like(x)
q_error = np.zeros_like(x)

# 4. DPCM encoding: prediction and quantization
for i in range(1, len(x)):
    predicted[i] = x[i - 1]               # predicted value
    error[i] = x[i] - predicted[i]        # prediction error
    q_error[i] = step_size * np.round(error[i] / step_size)  # quantized error

# 5. Reconstruction
reconstructed = np.zeros_like(x)
for i in range(1, len(x)):
    reconstructed[i] = reconstructed[i - 1] + q_error[i]

# 6. Plotting
plt.figure(figsize=(10, 8))

plt.subplot(4, 1, 1)
plt.plot(t, x, color='blue')
plt.title("Original Signal")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)

plt.subplot(4, 1, 2)
plt.plot(t, error, color='green')
plt.title("Prediction Error")
plt.xlabel("Time (s)")
plt.ylabel("Error")
plt.grid(True)

plt.subplot(4, 1, 3)
plt.plot(t, q_error, color='red')
plt.title("Quantized Error")
plt.xlabel("Time (s)")
plt.ylabel("Quantized Error")
plt.grid(True)

plt.subplot(4, 1, 4)
plt.plot(t, reconstructed, color='purple')
plt.title("Reconstructed Signal")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)

plt.tight_layout()
plt.show()