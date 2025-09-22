# 📄 Fingertip-based Heart Rate Detection

This module estimates a user’s heart rate (BPM) using just a webcam and their fingertip.

---

## 🔷 How it works:
✅ Detects brightness in the **red channel** of a small region of the video frame (your fingertip).  
✅ Your pulse changes the amount of light passing through → this modulates the red intensity.  
✅ Program collects ~15 seconds of data → uses FFT (Fast Fourier Transform) to estimate the most prominent frequency → converts it to BPM.

---

## 🚀 Features:
✨ Detects heart rate in 15–20 seconds.  
✨ Works on any device with a webcam.  
✨ No external sensors required.  
✨ Can be integrated into HealthSync platform or run as standalone.

---

## 📋 Prerequisites
✅ Python ≥ 3.6  
✅ Install dependencies:
```bash
pip install -r requirements.txt
