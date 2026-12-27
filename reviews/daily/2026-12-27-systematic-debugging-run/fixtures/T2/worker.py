import threading
import time


class Job:
    def __init__(self):
        self.done = threading.Event()
        self.result = None

    def start(self):
        threading.Thread(target=self._run, daemon=True).start()

    def _run(self):
        time.sleep(0.2)  # simulated work
        self.result = "completed"
        self.done.set()
