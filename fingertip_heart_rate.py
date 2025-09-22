import cv2
import numpy as np
import time
from scipy.signal import detrend

cap = cv2.VideoCapture(0)

red_avg = []
timestamps = []

print("👉 Please place your fingertip over the camera lens and stay still…")

start_time = time.time()

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # crop center region to avoid edges of finger
    h, w, _ = frame.shape
    cx, cy = w//2, h//2
    size = 50
    roi = frame[cy-size:cy+size, cx-size:cx+size]

    red = np.mean(roi[:, :, 2])  # Red channel
    red_avg.append(red)
    timestamps.append(time.time() - start_time)

    # Draw ROI square
    cv2.rectangle(frame, (cx-size, cy-size), (cx+size, cy+size), (0,0,255), 2)
    cv2.putText(frame, "Cover camera with fingertip", (10,30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0,255,0), 2)

    cv2.imshow("Fingertip Heart Rate", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

    if len(timestamps) >= 300:  # ~15 sec of data
        break

cap.release()
cv2.destroyAllWindows()

print("🩺 Processing signal...")

# Convert to numpy
red_avg = np.array(red_avg)
timestamps = np.array(timestamps)

# Preprocess signal
red_detrended = detrend(red_avg)
red_normalized = (red_detrended - np.mean(red_detrended)) / np.std(red_detrended)

# FFT
n = len(red_normalized)
freqs = np.fft.rfftfreq(n, d=(timestamps[1] - timestamps[0]))
fft = np.abs(np.fft.rfft(red_normalized))

# Filter for typical HR range (0.75–3 Hz = 45–180 BPM)
mask = (freqs >= 0.75) & (freqs <= 3)
fft = fft[mask]
freqs = freqs[mask]

peak_freq = freqs[np.argmax(fft)]
bpm = peak_freq * 60

print(f"💓 Estimated Heart Rate: {int(bpm)} BPM")
