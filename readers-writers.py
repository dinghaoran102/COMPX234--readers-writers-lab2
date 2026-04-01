import threading 
import time
import random

class ReadersWritersMonitor:
    def _init_(self):
        self.readers = 0
        self.writers = 0

        self.condition = threading.Condition()


def start_read(self):
    with self.condition:
        while self.writers > 0:
            self.condition.wait()

            self.readers += 1
            print(f"reader stops reading.activve readers = {self.readers}")
            def end-read(self):