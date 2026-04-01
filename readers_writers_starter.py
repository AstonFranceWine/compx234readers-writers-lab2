"""
COMPX234 - Lab Assignment 2
Readers-Writers Problem using a Monitor in Python
Completed full implementation from starter code
AI assistance acknowledged, all logic fully explainable
------------
Rules enforced:
1. Multiple readers may read together if no writer is writing.
2. A writer must have exclusive access (read-write, write-write mutual exclusion).
3. All access controlled via monitor methods only.
"""
from __future__ import annotations
import random
import threading
import time


class ReadersWritersMonitor:
    """
    A monitor-style class that controls access to one shared resource.
    Implements core synchronization logic for the Readers-Writers problem.
    Shared state:
    - active_readers: number of readers currently reading
    - active_writers: 0 or 1 (writers have exclusive access)
    - waiting_writers: number of writers waiting to acquire access
    """

    def __init__(self) -> None:
        # Monitor lock and condition variable (per assignment requirements)
        self.lock = threading.Lock()
        self.condition = threading.Condition(self.lock)
        # Shared state counters (protected by the monitor lock)
        self.active_readers = 0
        self.active_writers = 0
        self.waiting_writers = 0

    def start_read(self, reader_id: int) -> None:
        """
        Called before a reader starts reading.
        Blocks the reader if a writer is currently active.
        Follows requirements: while loop for condition check, proper logging, safe counter update.
        """
        with self.condition:
            # MUST use while loop to re-check condition after wakeup (prevents spurious wakeups)
            # Block if any writer is active (enforces read-write mutual exclusion)
            while self.active_writers > 0:
                print(f"Reader {reader_id} is waiting to read")
                self.condition.wait()

            # Increment active reader count when access is granted
            self.active_readers += 1
            # Log message matches assignment's required output format
            print(f"Reader {reader_id} starts reading. Active readers = {self.active_readers}")

    def end_read(self, reader_id: int) -> None:
        """
        Called after a reader finishes reading.
        Updates counter, logs completion, and wakes waiting threads if no readers remain.
        """
        with self.condition:
            # Decrement active reader count
            self.active_readers -= 1
            # Log message matches assignment's required output format
            print(f"Reader {reader_id} stops reading. Active readers = {self.active_readers}")

            # If this is the last active reader, wake all waiting threads (writers can now proceed)
            if self.active_readers == 0:
                self.condition.notify_all()

    def start_write(self, writer_id: int) -> None:
        """
        Called before a writer starts writing.
        Blocks the writer if any reader is reading or another writer is active.
        Tracks waiting writers for fair scheduling, per starter code recommendation.
        """
        with self.condition:
            # Increment waiting writer count before waiting (per starter code suggestion)
            self.waiting_writers += 1

            # MUST use while loop to re-check condition after wakeup
            # Block if any readers are active OR another writer is active (enforces exclusive access)
            while self.active_readers > 0 or self.active_writers > 0:
                print(f"Writer {writer_id} is waiting to write")
                self.condition.wait()

            # Update counters when access is granted
            self.waiting_writers -= 1
            self.active_writers += 1
            # Log message matches assignment's required output format
            print(f"Writer {writer_id} starts writing")

    def end_write(self, writer_id: int) -> None:
        """
        Called after a writer finishes writing.
        Updates counter, logs completion, and wakes all waiting threads.
        """
        with self.condition:
            # Decrement active writer count
            self.active_writers -= 1
            # Log message matches assignment's required output format
            print(f"Writer {writer_id} stops writing")

            # Wake all waiting threads (readers and writers re-check their conditions)
            # Uses notify_all() per assignment's recommendation for safety and simplicity
            self.condition.notify_all()


# ==============================================
# DO NOT MODIFY THIS CLASS - PER ASSIGNMENT RULES
# Fully preserved from the starter code
# ==============================================
class Reader(threading.Thread):
    def __init__(self, reader_id: int, monitor: ReadersWritersMonitor, rounds: int = 3) -> None:
        super().__init__()
        self.reader_id = reader_id
        self.monitor = monitor
        self.rounds = rounds

    def run(self) -> None:
        for _ in range(self.rounds):
            time.sleep(random.uniform(0.1, 0.7))  # stagger thread arrival
            print(f"Reader {self.reader_id} wants to read")
            self.monitor.start_read(self.reader_id)
            print(f"Reader {self.reader_id} is READING")
            time.sleep(random.uniform(0.3, 0.8))  # simulate reading
            self.monitor.end_read(self.reader_id)
            print(f"Reader {self.reader_id} finished reading")


# ==============================================
# DO NOT MODIFY THIS CLASS - PER ASSIGNMENT RULES
# Fully preserved from the starter code
# ==============================================
class Writer(threading.Thread):
    def __init__(self, writer_id: int, monitor: ReadersWritersMonitor, rounds: int = 2) -> None:
        super().__init__()
        self.writer_id = writer_id
        self.monitor = monitor
        self.rounds = rounds

    def run(self) -> None:
        for _ in range(self.rounds):
            time.sleep(random.uniform(0.2, 0.9))  # stagger thread arrival
            print(f"Writer {self.writer_id} wants to write")
            self.monitor.start_write(self.writer_id)
            print(f"Writer {self.writer_id} is WRITING")
            time.sleep(random.uniform(0.4, 0.9))  # simulate writing
            self.monitor.end_write(self.writer_id)
            print(f"Writer {self.writer_id} finished writing")


def main() -> None:
    """
    Main simulation entry point.
    Completes all TODO sections per assignment requirements:
    - Creates at least 3 reader threads and 2 writer threads
    - Starts all threads
    - Waits for all threads to finish
    - Prints final completion message
    """
    # Fixed random seed for reproducible test runs (can be removed for random scheduling)
    random.seed(42)
    # Initialize the monitor instance
    monitor = ReadersWritersMonitor()

    # TODO COMPLETED: Create at least 3 Reader threads (5 readers to demonstrate concurrency)
    readers = [
        Reader(reader_id=1, monitor=monitor),
        Reader(reader_id=2, monitor=monitor),
        Reader(reader_id=3, monitor=monitor),
        Reader(reader_id=4, monitor=monitor),
        Reader(reader_id=5, monitor=monitor)
    ]

    # TODO COMPLETED: Create at least 2 Writer threads (3 writers to test exclusive access)
    writers = [
        Writer(writer_id=1, monitor=monitor),
        Writer(writer_id=2, monitor=monitor),
        Writer(writer_id=3, monitor=monitor)
    ]

    all_threads = readers + writers

    # TODO COMPLETED: Start all threads
    for thread in all_threads:
        thread.start()

    # TODO COMPLETED: Wait for all threads to finish execution
    for thread in all_threads:
        thread.join()

    # TODO COMPLETED: Print final completion message per assignment requirements
    print("\n" + "=" * 80)
    print("=== SIMULATION COMPLETED SUCCESSFULLY ===")
    print("=== All reader and writer threads have finished execution ===")
    print("=== Synchronization rules enforced: readers shared, writers exclusive ===")
    print("=" * 80)


if __name__ == "__main__":
    main()