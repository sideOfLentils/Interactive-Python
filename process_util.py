#!/usr/bin/python3
import subprocess
import queue
import threading

# still a work in progress;
class my_process:
    def __init__(self, executable="/challenge/run"):
        self.write_q = queue.Queue()
        self.p = subprocess.Popen(executable, stdout=subprocess.PIPE, stdin=subprocess.PIPE)
        self.t = threading.Thread(target=self.thread_write, args=(self.p.stdin,), daemon=True)
        self.t.start()
    
    # need a run method or else threading complains
    def run(self):
        self.t.join()

    def read_line(self):
        return self.p.stdout.readline()

    def read_suffix_after(self, prefix):
        if prefix == self.p.stdout.read(prefix_len):
            return self.stdout.readline()
        return "invalid prefix"

    def read_bytes(self, n):
        return self.p.stdout.read(n)

    def skip_line(self):
        self.stdout.readline()

    def write_line(self, my_input):
        self.write_q.put(my_input.encode() + b"\n")

    # process info and put on write_q to write in main thread
    def thread_write(self, my_in):
        while True:
            to_write = self.write_q.get()
            print("writing", to_write)
            my_in.write(to_write)
            my_in.flush()
