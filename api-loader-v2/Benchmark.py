from time import perf_counter
import psutil
class Benchmark(object):
    def __init__(self, name) -> None:
        self.name = name

    def __enter__(self):
        self.time_start = perf_counter()
        return self
    
    def __exit__(self, exc_type, exc_value, traceback):
        self.time_end = perf_counter()
        self.duration = self.time_end- self.time_start
        print(f"{self.name} a pris {self.duration:.3f} seconds")
        print(f"RAM memory % used for {self.name}:", psutil.virtual_memory()[2])
        return False
    
