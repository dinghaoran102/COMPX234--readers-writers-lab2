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
            

            def end_read(self):
                with self.condition:
                    self.readers -= 1

                if self.readers == 0:
                    self.condition.notify_all()

            def start_write(self):
            with self.condition:
                while self.readers > 0 or self.writers > 0:
                    self.writers += 1
                    print("writers start writing")
            def end_write(self):
                with self.condition:
                    self.writers -= 1
                    print("Writer stops writing")
                    self.condition.notify_all()

            class Reader(threading.Thread):
                def _init_(self,reader_id,monitor):
                    super()._init_()
                    self.reader_id = reader_id
                    self.monitor = monitor

            def run(self):
                