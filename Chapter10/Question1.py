import time

class Timer:
    def enter(self):
        self.start = time.time()
        return self

    def exit(self, exc_type, exc_val, exc_tb):
        end = time.time()
        print(f"Execution took {end - self.start:.2f} seconds")
        
with Timer():
    for i  in range(1000000):
        pass