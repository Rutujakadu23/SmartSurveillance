import cv2

class ObjectTracker:
    def __init__(self):
        self.trackers = []

    def add_tracker(self, frame, bbox):
        tracker = cv2.TrackerCSRT_create()
        tracker.init(frame, bbox)
        self.trackers.append(tracker)

    def update(self, frame):
        boxes = []
        for tracker in self.trackers:
            success, box = tracker.update(frame)
            if success:
                boxes.append(tuple(map(int, box)))
        return boxes