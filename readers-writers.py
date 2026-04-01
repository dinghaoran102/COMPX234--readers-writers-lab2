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
                time.sleep(random.uniform 0.1,0.5)
                print(f"Reader{self.reader_id}is waiting to read")

                self.monitor.start_read()

                time.sleep(random.uniform(0.5,1.5))

    class Writer(threading.Thread):
        def_init_(self,writer_id,monitor):
        super()._init_()
        self.writer_id = writer_id
        self.monitor = monitor

        def run(slef):

            print(f"writer{self.writer_id}is waiting to write")

            self.monitor.start_write()

            time.sleep(random.uniform(1.0,2.0))

            self.monitor.end_write()