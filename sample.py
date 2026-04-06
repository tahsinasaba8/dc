import numpy as np
import matplotlib.pyplot as plt
from scipy.interpolate import interp1d

# 1. Original continuous-time signal
t = np.linspace(0, 1, 1000)  
f = 5                         
x = np.sin(2 * np.pi * f * t) 
# 2. Sampling
fs = 20                       
ts = np.arange(0, 1, 1/fs)    
xs = np.sin(2 * np.pi * f * ts) 
# 3. Reconstruction using linear interpolation
interp_func = interp1d(ts, xs, kind='linear')
t_new = np.linspace(ts.min(), ts.max(), 1000)
x_recon = interp_func(t_new)
# 4. Plotting
plt.figure(figsize=(12, 8))
# Original continuous signal
plt.subplot(3, 1, 1)
plt.plot(t, x, color='blue')
plt.title("Original Continuous Signal")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)
# Sampled signal 
plt.subplot(3, 1, 2)
plt.stem(ts, xs, basefmt=" ")
plt.title("Sampled Signal")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)
# Reconstructed signal
plt.subplot(3, 1, 3)
plt.plot(t, x, label="Original Signal", color='blue')
plt.plot(t_new, x_recon, '--', label="Reconstructed Signal", color='red')
plt.scatter(ts, xs, color='black', zorder=5)
plt.title("Signal Reconstruction")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()