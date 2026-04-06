import numpy as np
import matplotlib.pyplot as plt

x = [1, 1, 0, 1, 0, 1]
bp = 1e-6

print("Binary information at transmitter:", x)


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

# Binary FSK Modulation

A = 5
br = 1 / bp
f1 = br * 8   # for bit 1
f2 = br * 2   # for bit 0

t2 = np.linspace(0, bp, 99)
ss = len(t2)

m = []

for i in range(len(x)):
    if x[i] == 1:
        y = A * np.cos(2 * np.pi * f1 * t2)
    else:
        y = A * np.cos(2 * np.pi * f2 * t2)
    m.extend(y)

m = np.array(m)
t3 = np.linspace(0, bp*len(x), len(m))

plt.subplot(3,1,2)
plt.plot(t3, m)
plt.grid(True)
plt.xlabel('Time(sec)')
plt.ylabel('Amplitude (volt)')
plt.title('Waveform for Binary FSK Modulation')

# Binary FSK Demodulation
mn = []
for n in range(ss, len(m)+1, ss):
    t = np.linspace(0, bp, ss)
    y1 = np.cos(2 * np.pi * f1 * t)
    y2 = np.cos(2 * np.pi * f2 * t)
    segment = m[n-ss:n]
    mm = y1 * segment
    mmm = y2 * segment
    z1 = np.trapz(mm, t)
    z2 = np.trapz(mmm, t)
    zz1 = round(2 * z1 / bp)
    zz2 = round(2 * z2 / bp)
    if zz1 > A/2:
        a = 1
    else:
        a = 0
    mn.append(a)
print("Binary information at Receiver:", mn)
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
plt.ylabel('Amplitude (volt)')
plt.xlabel('Time (sec)')
plt.title('Received Information after FSK Demodulation')
plt.tight_layout()
plt.show()