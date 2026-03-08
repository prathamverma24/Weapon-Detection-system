# Weapon Detection System (OpenCV + Haar Cascade)

## 1) Project Overview
This project is a real-time **weapon (gun) detection system** built with Python and OpenCV.
It captures live video from your webcam, runs a trained Haar Cascade model (`gun_cascade.xml`) on each frame, draws bounding boxes around detected guns, plays an alarm beep, saves an evidence image, and prints detection status with timestamp.

## 2) Complete Workflow (End-to-End)
1. Import required libraries (`cv2`, `imutils`, `winsound`, etc.).
2. Load the pre-trained cascade model from `gun_cascade.xml`.
3. Start webcam stream using `cv2.VideoCapture(0)`.
4. Continuously read frames inside an infinite loop.
5. Resize frame to fixed width for consistent processing speed.
6. Convert frame to grayscale (Haar cascade works on grayscale intensity features).
7. Run `detectMultiScale()` to locate potential gun regions.
8. If at least one gun is detected:
   - set detection flag,
   - play alert beep,
   - save current frame as `gun_detected.jpg`,
   - overlay warning text.
9. Draw rectangle(s) for detected region(s).
10. Display live processed frame in OpenCV window.
11. Exit loop when user presses `q`.
12. Release camera and close OpenCV windows.
13. Print final detection summary with current date-time.

## 3) Why Each Module Is Used
- **numpy (`np`)**: General numeric array operations. (In this script, imported but not directly used.)
- **cv2**: Core computer vision library for webcam access, image conversion, detection, drawing, UI window, and saving image.
- **imutils**: Convenience utilities; here used for easy resizing (`imutils.resize`).
- **datetime**: Adds timestamp to final console log.
- **winsound**: Windows-only sound API to produce alert beep when gun is detected.

## 4) Why XML File Is Used (`gun_cascade.xml`)
OpenCV Haar Cascade detectors store learned model parameters in XML format. This XML file contains:
- feature type (`HAAR`),
- stage-wise boosted classifier data,
- thresholds and weak classifiers,
- detection window size (`40x40` base window),
- cascade configuration used by `cv2.CascadeClassifier`.

Without this XML model, your script has **no learned knowledge** of what a gun looks like, so detection cannot run.

## 5) Line-by-Line Code Explanation (`gun.py`)
Source file: [gun.py](./gun.py)

1. `import numpy as np`  
   Imports NumPy with alias `np` for array/math operations (currently unused).
2. `import cv2`  
   Imports OpenCV module.
3. `import imutils`  
   Imports helper functions for image/video manipulation.
4. `import datetime`  
   Imports datetime utilities for logging timestamps.
5. `import winsound`  
   Imports Windows beep sound module.
6. *(blank line)*  
   Visual separation.
7. `gun_cascading = cv2.CascadeClassifier(`  
   Starts creating a cascade classifier object.
8. `'C:\\Users\\Pratham Verma\\OneDrive\\Desktop\\PROJECTS\\weapondetect\\gun_cascade.xml')`  
   Loads trained gun cascade XML from absolute path.
9. *(blank line)*
10. `camera = cv2.VideoCapture(0)`  
    Opens default webcam (index `0`).
11. *(blank line)*
12. `gun_exist = False`  
    Boolean flag to track whether any gun was detected during session.
13. *(blank line)*
14. `while True:`  
    Starts infinite loop for continuous real-time processing.
15. *(blank line)*
16. `ret, frame = camera.read()`  
    Reads one frame from webcam. `ret` indicates read success; `frame` holds image.
17. *(blank line)*
18. `frame = imutils.resize(frame, width=500)`  
    Resizes frame to width 500 px, keeping aspect ratio.
19. `gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)`  
    Converts BGR color frame to grayscale for cascade detection.
20. *(blank line)*
21. `gun = gun_cascading.detectMultiScale(gray, 1.5, 8, minSize=(150,150))`  
    Runs detector on grayscale frame.  
    - `1.5`: scale factor between image pyramids.  
    - `8`: minimum neighbors to reduce false positives.  
    - `minSize=(150,150)`: ignore very small detections.
22. *(blank line)*
23. `if len(gun) > 0:`  
    Checks if detector returned at least one region.
24. `gun_exist = True`  
    Marks that a gun was detected at least once.
25. *(blank line)*
26. `winsound.Beep(1000, 500)`  
    Plays alert tone at 1000 Hz for 500 ms.
27. *(blank line)*
28. `cv2.imwrite("gun_detected.jpg", frame)`  
    Saves current frame to disk as evidence image.
29. *(blank line)*
30. `cv2.putText(frame, "GUN DETECTED!", (20,40),`  
    Begins drawing warning text on frame.
31. `            cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 3)`  
    Completes text styling: font, scale, red color, thickness.
32. *(blank line)*
33. `for (x,y,w,h) in gun:`  
    Iterates through all detected regions.
34. `    cv2.rectangle(frame, (x,y), (x+w, y+h), (255,0,0), 2)`  
    Draws blue rectangle around each detected gun.
35. *(blank line)*
36. `cv2.imshow('Gun Detect', frame)`  
    Displays processed frame in window titled `Gun Detect`.
37. *(blank line)*
38. `key = cv2.waitKey(1) & 0xFF`  
    Waits 1 ms for key press and masks result for compatibility.
39. `if key == ord('q'):`  
    Checks whether key pressed is `q`.
40. `    break`  
    Exits processing loop.
41. *(blank line)*
42. `camera.release()`  
    Releases webcam resource.
43. `cv2.destroyAllWindows()`  
    Closes all OpenCV GUI windows.
44. *(blank line)*
45. `if gun_exist:`  
    If at least one detection occurred in session.
46. `    print("Gun Detected at:", datetime.datetime.now())`  
    Prints positive detection message with timestamp.
47. `else:`  
    If no detections occurred.
48. `    print("No Gun Detected at:", datetime.datetime.now())`  
    Prints negative detection message with timestamp.

## 6) Tech Stack
- **Language**: Python 3
- **Computer Vision**: OpenCV (`cv2`)
- **Image Utilities**: `imutils`
- **Numerical Support**: NumPy
- **OS-specific Alert**: `winsound` (Windows)
- **Model Format**: OpenCV Haar Cascade XML
- **Input Device**: System webcam

## 7) How to Run
1. Install dependencies:
   ```bash
   pip install opencv-python imutils numpy
   ```
2. Ensure `gun.py` and `gun_cascade.xml` are in the same project folder.
3. Run:
   ```bash
   python gun.py
   ```
4. Press `q` to stop.

## 8) Important Notes / Limitations
- The current XML path in code is absolute and machine-specific.
- `winsound` only works on Windows.
- Haar cascades are lightweight but can produce false positives/negatives.
- No confidence score is printed in this implementation.
- `numpy` is imported but currently unused.

## 9) Suggested Improvements
- Use relative path for XML (`gun_cascade.xml`) for portability.
- Validate camera read (`if not ret: break`) to avoid crashes.
- Add cooldown to avoid repeated beeps and repeated overwriting of image.
- Log detections to CSV/database.
- Upgrade to YOLOv8/YOLO11 for better accuracy on real-world scenes.

## 10) Interview Questions (with Short Answers)
1. **Why convert frame to grayscale before detection?**  
   Haar features use intensity contrast, so grayscale reduces computation and preserves required information.

2. **What does `detectMultiScale` do?**  
   It scans the image at multiple scales and returns bounding boxes for regions that match the cascade model.

3. **Why is `minNeighbors` important?**  
   It controls strictness. Higher values reduce false positives but may miss true objects.

4. **What is the role of cascade stages?**  
   Early stages quickly reject non-object windows; later stages perform deeper checks, improving speed.

5. **Why use `imutils.resize`?**  
   To standardize frame size and reduce processing load for real-time performance.

6. **What are drawbacks of Haar cascades?**  
   Lower robustness in complex lighting/angles/occlusion compared to modern deep learning detectors.

7. **How would you reduce false alarms in this system?**  
   Tune `scaleFactor`, `minNeighbors`, `minSize`, add temporal consistency checks, or switch to a DNN model.

8. **Why release camera and destroy windows explicitly?**  
   To free hardware/UI resources and avoid camera lock issues.

9. **How would you make this cross-platform?**  
   Replace `winsound` with a platform-independent audio library and avoid hard-coded Windows paths.

10. **Difference between Haar and YOLO for weapon detection?**  
    Haar is fast/lightweight but less accurate; YOLO is more accurate and robust but heavier computationally.

11. **Why keep `gun_exist` flag?**  
    It tracks session-level state so final output summarizes whether detection happened at least once.

12. **What production features are missing?**  
    Authentication, event logging, model confidence thresholding, retry/error handling, and alert integrations (SMS/email).

## 11) Quick Architecture Summary
- **Input Layer**: Webcam stream (`VideoCapture`)  
- **Preprocessing Layer**: Resize + grayscale conversion  
- **Detection Layer**: Haar Cascade XML model via `detectMultiScale`  
- **Response Layer**: Beep + overlay text + save snapshot + bounding box  
- **Control Layer**: Keyboard exit and resource cleanup  
- **Reporting Layer**: Terminal timestamp output

---
This README is tailored to the current code in `gun.py` and model file `gun_cascade.xml`.
