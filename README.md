<img width="1920" height="1020" alt="spider_image2" src="https://github.com/user-attachments/assets/e063c074-31e3-4b5f-ab9d-71ef83451294" />
# Human Pose Estimation
 
Real-time human pose estimation from a webcam using Python, OpenCV and MediaPipe Pose (BlazePose). The app detects 33 body landmarks, draws the skeleton and calculates joint angles.
 
## Features
 
- Real-time detection of 33 body landmarks
- Skeleton overlay on the live video feed
- Normalized landmark coordinates (x, y, z) and visibility scores
- Joint angle calculation from landmark geometry
 
## Requirements
 
- Python 3
- A webcam
- `mediapipe`, `opencv-python`, `numpy`
 
## How It Works
 
1. OpenCV captures a frame.
2. The frame is converted from BGR to RGB.
3. MediaPipe Pose predicts the landmarks.
4. If a pose is detected, landmarks and connections are drawn.
5. Joint angles are calculated and the frame is displayed.
 <img width="1920" height="1020" alt="spider_image2" src="https://github.com/user-attachments/assets/5d335b64-952f-4107-a22f-74680d50419c" />

### Joint Angles
 
For points A, B and C, with the joint at B (for example shoulder, elbow, wrist):
 
```
θ = arccos( (BA · BC) / (|BA| |BC|) )
```
 
Convert `x` and `y` to pixel coordinates first, so the frame's aspect ratio does not distort the angle:
 
```python
px, py = int(landmark.x * width), int(landmark.y * height)
```
 
## Limitations
 
- Accuracy depends on lighting, camera position and body visibility.
- Occluded or out-of-frame landmarks can be unreliable; check `visibility`.
- `z` is relative depth, not a metric distance.
- 2D angles are affected by camera perspective.
- Performance depends on hardware and resolution.
 
## Future Improvements
 
- Visibility-based filtering of measurements
- Temporal smoothing and movement tracking
- Exercise-specific posture detection
- 3D angle analysis and data recording
 
## References
 
- [MediaPipe Pose Landmarker](https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker)
- [BlazePose: On-device Real-time Body Pose Tracking](https://arxiv.org/abs/2006.10204)
- [OpenCV Documentation](https://docs.opencv.org/)
 
