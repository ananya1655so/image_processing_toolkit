import cv2
import sys

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

def apply_mode(frame, mode):
    if mode == "edge":
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        result = cv2.Canny(gray, 100, 200)
        return cv2.cvtColor(result, cv2.COLOR_GRAY2BGR)

    elif mode == "blur":
        return cv2.GaussianBlur(frame, (15, 15), 0)

    elif mode == "gray":
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

    elif mode == "face":
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
        output = frame.copy()
        for (x, y, w, h) in faces:
            cv2.rectangle(output, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(output, "Face", (x, y - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        return output

    else:
        return frame  

def draw_ui(frame, mode):
    """Draw mode label and controls on frame."""
    h, w = frame.shape[:2]
    overlay = frame.copy()

    # Top bar background
    cv2.rectangle(overlay, (0, 0), (w, 50), (0, 0, 0), -1)
    cv2.addWeighted(overlay, 0.5, frame, 0.5, 0, frame)

    mode_label = f"Mode: {mode.upper()}"
    cv2.putText(frame, mode_label, (10, 32),
                cv2.FONT_HERSHEY_SIMPLEX, 0.9, (255, 255, 255), 2)

    controls = "1:Original  2:Edge  3:Blur  4:Gray  5:Face  Q:Quit"
    cv2.putText(frame, controls, (10, h - 10),
                cv2.FONT_HERSHEY_SIMPLEX, 0.45, (200, 200, 200), 1)
    return frame

def run_webcam():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    mode = "original"
    print("Controls: 1=Original | 2=Edge | 3=Blur | 4=Gray | 5=Face | Q=Quit")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        processed = apply_mode(frame, mode)
        processed = draw_ui(processed, mode)

        cv2.imshow("Real-Time Image Processing Toolkit", processed)

        key = cv2.waitKey(1) & 0xFF
        if key == ord('q') or key == ord('Q'):
            break
        elif key == ord('1'): mode = "original"
        elif key == ord('2'): mode = "edge"
        elif key == ord('3'): mode = "blur"
        elif key == ord('4'): mode = "gray"
        elif key == ord('5'): mode = "face"

    cap.release()
    cv2.destroyAllWindows()

def run_image(path):
    frame = cv2.imread(path)
    if frame is None:
        print(f"Error: Could not load image '{path}'")
        return

    mode = "original"
    print("Controls: 1=Original | 2=Edge | 3=Blur | 4=Gray | 5=Face | Q=Quit")

    while True:
        processed = apply_mode(frame, mode)
        processed_copy = processed.copy()
        draw_ui(processed_copy, mode)

        cv2.imshow("Real-Time Image Processing Toolkit", processed_copy)

        key = cv2.waitKey(0) & 0xFF
        if key == ord('q') or key == ord('Q'):
            break
        elif key == ord('1'): mode = "original"
        elif key == ord('2'): mode = "edge"
        elif key == ord('3'): mode = "blur"
        elif key == ord('4'): mode = "gray"
        elif key == ord('5'): mode = "face"

    cv2.destroyAllWindows()

if __name__ == "__main__":
    if len(sys.argv) > 1:
        run_image(sys.argv[1])
    else:
        run_webcam()
