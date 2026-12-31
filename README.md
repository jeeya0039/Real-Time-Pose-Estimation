## Overview

This project implements real-time human pose estimation using **MediaPipe Pose, OpenCV, and Python**. It detects and tracks human body landmarks from a live camera feed, visualizes skeletal connections, and extracts landmark coordinates for geometric analysis of body posture and joint movements.

The implementation uses Google's **BlazePose** model through the MediaPipe Pose solution to estimate 33 body landmarks in image coordinates. These landmarks provide a structured representation of the human body that can be used for joint angle calculations, movement analysis, and gesture-based applications.

### Key Features

- Real-time human pose detection using a webcam.
- Detection of 33 body landmarks using MediaPipe Pose.
- Visualization of landmarks and skeletal connections.
- Extraction of normalized landmark coordinates (x, y, z).
- Landmark visibility analysis to assess detection confidence.
- Geometric calculation of joint angles using body landmark coordinates.
- Foundation for posture analysis and movement tracking applications.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core implementation and processing logic |
| MediaPipe Pose | Machine learning-based human pose estimation |
| BlazePose | Underlying pose estimation model |
| OpenCV | Camera input, frame processing, and visualization |
| NumPy | Numerical operations and coordinate calculations |

## System Architecture

The application follows a frame-by-frame processing pipeline:

1. **Video Acquisition:** OpenCV captures frames from the webcam.
2. **Image Preprocessing:** Frames are converted from BGR to RGB format for MediaPipe compatibility.
3. **Pose Estimation:** MediaPipe Pose processes each frame and predicts 33 body landmarks.
4. **Landmark Extraction:** Landmark coordinates and visibility scores are retrieved.
5. **Skeletal Visualization:** Detected landmarks and predefined connections are rendered onto the frame.
6. **Geometric Analysis:** Selected landmarks are used to calculate joint angles.
7. **Output Display:** OpenCV displays the processed video stream in real time.

## Implementation Details

### 1. Environment Setup and Dependencies

The implementation uses Python libraries for computer vision, machine learning inference, and numerical computation.

Install the required dependencies:

```bash
pip install mediapipe opencv-python numpy
```

Import the required libraries:

```python
import cv2
import mediapipe as mp
import numpy as np
import math
```

MediaPipe provides the pose estimation pipeline, while OpenCV handles video capture and image display.

### 2. Real-Time Camera Capture

OpenCV's `VideoCapture` interface is used to access the system camera.

```python
cap = cv2.VideoCapture(0)
```

The application continuously reads frames from the camera. Each frame is passed through the pose estimation pipeline.

The camera index `0` typically represents the default webcam. Other camera devices may require a different index.

Before processing, frames are converted from BGR to RGB because MediaPipe expects RGB image input.

```python
image = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
```

### 3. Pose Detection and Landmark Visualization

MediaPipe Pose uses the BlazePose model to estimate 33 anatomical landmarks across the human body.

The detected landmarks represent important body regions, including:

- Face and head
- Shoulders and upper body
- Elbows and wrists
- Hips
- Knees
- Ankles and feet

The MediaPipe Pose solution provides landmark coordinates and associated visibility values.

Each landmark contains:

| Attribute | Description |
|---|---|
| `x` | Normalized horizontal coordinate |
| `y` | Normalized vertical coordinate |
| `z` | Relative depth coordinate |
| `visibility` | Estimated likelihood that the landmark is visible in the image |

The normalized x and y coordinates can be converted into pixel coordinates using the image dimensions:

```python
height, width, channels = frame.shape

cx = int(landmark.x * width)
cy = int(landmark.y * height)
```

The extracted landmarks are visualized using MediaPipe's drawing utilities, which render the body keypoints and skeletal connections onto the camera frame.

### 4. Landmark Connections and Skeletal Graph Structure

The human body can be represented as a graph:

\[
G = (V,E)
\]

Where:

- \(V\) represents the set of 33 detected body landmarks.
- \(E\) represents the connections between anatomically related landmarks.

Each landmark acts as a node, while connections represent relationships between body joints.

MediaPipe provides a predefined pose connection structure that defines how these landmarks are connected.

For example:

- Shoulder -> Elbow
- Elbow -> Wrist
- Hip -> Knee
- Knee -> Ankle

This graph representation transforms individual landmark predictions into a structured skeletal model.

The connections can be used for analyzing body alignment, joint movement, and posture.

### 5. Landmark Extraction and Detection Handling

After processing an image, MediaPipe returns pose estimation results.

The implementation checks whether pose landmarks were successfully detected before accessing their coordinates.

```python
if results.pose_landmarks:
    for landmark in results.pose_landmarks.landmark:
        x = landmark.x
        y = landmark.y
        z = landmark.z
        visibility = landmark.visibility
```

Detection handling is important because landmarks may not always be available due to:

- Partial body visibility.
- Occlusion between body parts.
- Poor lighting conditions.
- Rapid movement.
- The subject moving outside the camera frame.

Visibility scores can be used to identify potentially unreliable landmarks before performing geometric calculations.

### 6. Joint Angle Calculation Using Geometry

A key component of the implementation is calculating joint angles from detected body landmarks.

The approach uses basic geometric principles commonly applied in robotics, computer vision, and motion analysis.

For example, the left elbow angle can be calculated using three landmarks:

- Point A: Left shoulder
- Point B: Left elbow
- Point C: Left wrist

The elbow is the vertex of the angle.

Given three points \(A\), \(B\), and \(C\), two vectors are constructed:

\[
\vec{BA} = A-B
\]

\[
\vec{BC} = C-B
\]

The angle between the vectors is calculated using the dot product:

\[
\theta = \cos^{-1}
\left(
\frac{\vec{BA}\cdot\vec{BC}}
{\|\vec{BA}\|\|\vec{BC}\|}
\right)
\]

The resulting angle is converted from radians to degrees:

\[
\theta_{\text{degrees}} =
\theta \times \frac{180}{\pi}
\]

This calculation can be applied to different joints by selecting the corresponding three landmarks.

Potential measurements include:

- Elbow flexion and extension.
- Shoulder positioning.
- Hip joint angles.
- Knee flexion and extension.

**Why joint angle calculation matters:**

Raw landmark coordinates provide positional information, but joint angles provide a more interpretable representation of body movement. This makes them useful for posture evaluation, exercise tracking, and movement analysis.

## Processing Pipeline

```text
         Webcam Input
              |
              v
       OpenCV Frame Capture
              |
              v
       BGR to RGB Conversion
              |
              v
       MediaPipe Pose Model
              |
              v
      33 Body Landmark Detection
              |
         +----+----+
         |         |
         v         v
   Landmark     Visibility
   Extraction   Assessment
         |         |
         +----+----+
              |
              v
      Skeletal Visualization
              |
              v
       Joint Angle Calculation
              |
              v
       Real-Time Output Display
```
## Technical Challenges

### Cross-platform deployment (Windows → mobile)
Development was done on Windows, but iOS builds require Xcode on macOS.
With no Mac available, testing moved to an Android device, which can be
built and deployed entirely from Windows. This allowed work on AR tracking
to continue.

### Slow build times
Full builds (code compilation, asset linking, packaging) were slow on older
hardware. Incremental builds, which recompile only changed code, shortened
the iteration cycle.

### Marker-to-object mapping regression
**Symptom:** After code changes, scanning the marker no longer rendered the
3D card. The app displayed `Reference Image Library.asset` instead.

**Likely cause:** The link between the tracked image and its 3D object was
overwritten while modifying the reference image library.

**Fix:** Traced recent changes, reassigned the marker to the card object, and
re-tested to confirm the assignment persisted.
## Applications

The pose estimation pipeline can serve as a foundation for several computer vision applications:

- **Fitness and Exercise Tracking:** Monitor joint positions and calculate movement angles during exercises.
- **Posture Analysis:** Identify body alignment and evaluate joint positioning.
- **Gesture Recognition:** Use body landmark configurations to identify gestures.
- **Human-Computer Interaction:** Enable interaction through body movements.
- **Movement Analysis:** Track changes in joint positions across consecutive video frames.

## Limitations and Considerations

- Landmark accuracy depends on camera positioning, lighting, and body visibility.
- Occlusion can result in missing or unreliable landmark predictions.
- The z-coordinate represents relative depth and should not be treated as direct metric depth without additional calibration.
- Joint angle calculations based on 2D image coordinates may be affected by camera perspective and body orientation.
- Real-time performance depends on hardware capabilities, image resolution, and model configuration.

## Future Improvements

- Implement additional joint angle calculations for full-body movement analysis.
- Introduce visibility-based filtering to reduce unreliable measurements.
- Add temporal tracking to analyze joint movements across consecutive frames.
- Implement exercise-specific posture detection.
- Explore 3D landmark analysis for improved spatial movement understanding.
- Add data recording and visualization for movement analysis over time.

## Project Structure

```text
Human-Pose-Estimation/
│
├── main.py                 # Main pose estimation implementation
├── requirements.txt        # Python dependencies
├── README.md               # Project documentation
│
├── media/                  # Optional demonstration images/videos
│
└── examples/               # Optional sample outputs
```

*The project structure can be adjusted to match the actual repository files.*

## Running the Project

1. Clone the repository:

```bash
git clone <YOUR_REPOSITORY_URL>
```

2. Navigate to the project directory:

```bash
cd Human-Pose-Estimation
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Run the implementation:

```bash
python main.py
```

5. Allow camera access when prompted. The application will display the live camera feed with detected body landmarks and skeletal connections.

## References

- [MediaPipe Pose Documentation](https://ai.google.dev/edge/mediapipe/solutions/vision/pose_landmarker)
- [BlazePose: On-device Real-time Body Pose Tracking](https://arxiv.org/abs/2006.10204)
- [OpenCV Documentation](https://docs.opencv.org/)
:::
