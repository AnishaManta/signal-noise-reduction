# Signal Noise Reduction using FFT
This project demonstrates how to remove high-frequency noise from a signal using **Fast Fourier Transform (FFT)** and a **Butterworth Low-pass Filter**.

## How it Works
1. **Time Domain to Frequency Domain**: We use FFT to identify noise frequencies.
2. **Filtering**: A Butterworth filter is applied to suppress frequencies above 10Hz.
3. **Recovery**: The cleaned signal is converted back to the time domain.
