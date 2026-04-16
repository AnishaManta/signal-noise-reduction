import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft, ifft

# Time axis
t = np.linspace(0, 1, 500)

# Original clean signal (sine wave)
freq = 5
clean_signal = np.sin(2 * np.pi * freq * t)

# Add noise
noise = 0.5 * np.random.randn(len(t))
noisy_signal = clean_signal + noise

# FFT of noisy signal
fft_values = fft(noisy_signal)

# Frequency axis
frequencies = np.fft.fftfreq(len(t), t[1] - t[0])

# Apply Low-pass filter (remove high frequency noise)
cutoff = 10
filtered_fft = fft_values.copy()
filtered_fft[np.abs(frequencies) > cutoff] = 0

# Inverse FFT to get filtered signal
filtered_signal = ifft(filtered_fft)

# Plot results
plt.figure(figsize=(12,8))

plt.subplot(3,1,1)
plt.plot(t, noisy_signal)
plt.title("Noisy Signal")

plt.subplot(3,1,2)
plt.plot(t, clean_signal)
plt.title("Original Clean Signal")

plt.subplot(3,1,3)
plt.plot(t, filtered_signal.real)
plt.title("Filtered Signal")

plt.tight_layout()
plt.show()