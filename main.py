import cv2
from surveillance.camera import Camera
from surveillance.motion_detector import MotionDetector
from surveillance.object_tracker import ObjectTracker
from surveillance.logger import Logger
import time

def main():
    cam = Camera(0).start()  # 0 for default webcam
    motion_detector = MotionDetector(min_area=500)
    tracker = ObjectTracker()
    logger = Logger()

    print("[INFO] Press 'q' to exit")

    time.sleep(2)  # Allow camera to warm up

    while True:
        frame = cam.read()
        if frame is None:
            continue

        motion_boxes = motion_detector.detect(frame)

        # Add trackers for new motion boxes
        for box in motion_boxes:
            tracker.add_tracker(frame, box)
            logger.log(box)

        # Update trackers
        tracked_boxes = tracker.update(frame)

        # Draw tracked objects
        for (x, y, w, h) in tracked_boxes:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        cv2.imshow("Smart Surveillance", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break

    cam.stop()
    cv2.destroyAllWindows()
    logger.save()

if __name__ == "__main__":
    main()