import numpy as np
import matplotlib.pyplot as plt

x = [1, 0, 1, 0, 1, 0, 1, 0, 1]
bp = 1e-6

print("Binary Information at transmitter:", x)
# Digital Signal Representation
bit = []
for n in range(len(x)):
    if x[n] == 1:
        se = np.ones(100)
    else:
        se = np.zeros(100)
    bit.extend(se)
bit = np.array(bit)
t1 = np.linspace(0, bp*len(x), len(bit))
plt.figure(figsize=(10,8))
plt.subplot(3,1,1)
plt.plot(t1, bit, linewidth=2.5)
plt.grid(True)
plt.axis([0, bp*len(x), -0.5, 1.5])
plt.ylabel('Amplitude (volt)')
plt.xlabel('Time (sec)')
plt.title('Transmitting Information as Digital Signal')

# BPSK Modulation
A = 5
br = 1 / bp
f = br * 2

t2 = np.linspace(0, bp, 99)
ss = len(t2)

m = []
for i in range(len(x)):
    if x[i] == 1:
        y = A * np.cos(2 * np.pi * f * t2)
    else:
        y = A * np.cos(2 * np.pi * f * t2 + np.pi)  # phase shift
    m.extend(y)
m = np.array(m)
t3 = np.linspace(0, bp*len(x), len(m))
plt.subplot(3,1,2)
plt.plot(t3, m)
plt.grid(True)
plt.xlabel('Time(sec)')
plt.ylabel('Amplitude (volt)')
plt.title('Waveform for Binary PSK Modulation')

# BPSK Demodulation
mn = []
for n in range(ss, len(m)+1, ss):
    t = np.linspace(0, bp, ss)
    carrier = np.cos(2 * np.pi * f * t)
    segment = m[n-ss:n]
    mm = carrier * segment
    z = np.trapz(mm, t)
    zz = round(2 * z / bp)

    if zz > 0:
        a = 1
    else:
        a = 0
    mn.append(a)
print("Binary Information at Receiver After PSK Demodulation:", mn)
# Reconstructed Signal
bit_rec = []
for n in range(len(mn)):
    if mn[n] == 1:
        se = np.ones(100)
    else:
        se = np.zeros(100)
    bit_rec.extend(se)
bit_rec = np.array(bit_rec)
t4 = np.linspace(0, bp*len(mn), len(bit_rec))
plt.subplot(3,1,3)
plt.plot(t4, bit_rec, linewidth=2.5)
plt.grid(True)
plt.axis([0, bp*len(mn), -0.5, 1.5])
plt.xlabel('Time(sec)')
plt.ylabel('Amplitude (volt)')
plt.title('Received Information as Digital Signal')

plt.tight_layout()
plt.show()