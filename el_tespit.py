import time
import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

mp_hands_connections = vision.HandLandmarksConnections
mp_draw = vision.drawing_utils
mp_draw_styles = vision.drawing_styles


options = vision.HandLandmarkerOptions(
    base_options=python.BaseOptions(model_asset_path="hand_landmarker.task"),
    running_mode=vision.RunningMode.VIDEO,
    num_hands=2,
)

cap = cv2.VideoCapture(0)
pTime = time.time()


with vision.HandLandmarker.create_from_options(options) as hands:
    while cap.isOpened():
        success, img = cap.read()
        if not success:
            break

        imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=imgRGB)

        timestamp_ms = time.monotonic_ns() // 1_000_000
        results = hands.detect_for_video(mp_image, timestamp_ms)

        if results.hand_landmarks:
            h, w, _ = img.shape
            for handLms in results.hand_landmarks:
                mp_draw.draw_landmarks(
                    img,
                    handLms,
                    mp_hands_connections.HAND_CONNECTIONS,
                    mp_draw_styles.get_default_hand_landmarks_style(),
                    mp_draw_styles.get_default_hand_connections_style(),
                )

                for id, lm in enumerate(handLms):
                    cx, cy = int(lm.x * w), int(lm.y * h)
                    if id == 4:
                        cv2.circle(img, (cx, cy), 9, (255, 0, 0), cv2.FILLED)

        cTime = time.time()
        fps = 1 / max(cTime - pTime, 1e-6)
        pTime = cTime

        cv2.putText(
            img,
            f"FPS: {int(fps)}",
            (10, 75),
            cv2.FONT_HERSHEY_PLAIN,
            3,
            (255, 0, 0),
            5,
        )
        cv2.imshow("img", img)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

cap.release()
cv2.destroyAllWindows()