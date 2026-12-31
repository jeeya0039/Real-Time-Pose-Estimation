import cv2
import mediapipe as mp
import numpy as np

mp_drawing = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose


def calculate_angle(a, b, c):
    """Angle in degrees at point b, formed by points a-b-c."""
    a, b, c = np.array(a), np.array(b), np.array(c)
    radians = (np.arctan2(c[1] - b[1], c[0] - b[0])
               - np.arctan2(a[1] - b[1], a[0] - b[0]))
    angle = np.abs(np.degrees(radians))
    return 360 - angle if angle > 180 else angle


def main():
    cap = cv2.VideoCapture(0)
    ids = [mp_pose.PoseLandmark.LEFT_SHOULDER.value,
           mp_pose.PoseLandmark.LEFT_ELBOW.value,
           mp_pose.PoseLandmark.LEFT_WRIST.value]

    with mp_pose.Pose(min_detection_confidence=0.5,
                      min_tracking_confidence=0.5) as pose:
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            results = pose.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))

            if results.pose_landmarks:
                mp_drawing.draw_landmarks(frame, results.pose_landmarks,
                                          mp_pose.POSE_CONNECTIONS)
                lm = results.pose_landmarks.landmark
                if all(lm[i].visibility > 0.5 for i in ids):
                    h, w = frame.shape[:2]
                    pts = [(lm[i].x * w, lm[i].y * h) for i in ids]
                    angle = calculate_angle(*pts)
                    elbow = (int(pts[1][0]), int(pts[1][1]))
                    cv2.putText(frame, f"{angle:.0f}", elbow,
                                cv2.FONT_HERSHEY_SIMPLEX, 0.8,
                                (255, 255, 255), 2)

            cv2.imshow("Pose Estimation", frame)
            if cv2.waitKey(10) & 0xFF == ord("q"):
                break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
