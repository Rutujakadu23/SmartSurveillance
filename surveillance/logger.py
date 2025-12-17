import pandas as pd
import datetime

class Logger:
    def __init__(self, file_name="tracking_log.csv"):
        self.file_name = file_name
        self.data = []

    def log(self, bbox):
        x, y, w, h = bbox
        timestamp = datetime.datetime.now()
        self.data.append({
            "timestamp": timestamp,
            "x": x,
            "y": y,
            "width": w,
            "height": h
        })

    def save(self):
        df = pd.DataFrame(self.data)
        df.to_csv(self.file_name, index=False)
        print(f"[INFO] Data saved to {self.file_name}")