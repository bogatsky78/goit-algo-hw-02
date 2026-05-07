import uuid
import random
import time
from queue import Queue

request_queue = Queue()

COUNT_OF_REQUESTS = 10
MAX_PROCESSING_PAUSE = 4

def generate_request():
    request_id = str(uuid.uuid4())[:8]
    priority = random.choice(["low", "medium", "high"])
    request = {"id": request_id, "priority": priority}
    request_queue.put(request)
    print(f"  [+] New request added: ID={request_id}, priority={priority}")
    return request


def process_request():
    if not request_queue.empty():
        request = request_queue.get()
        print(f"  [*] Processing request: ID={request['id']}, priority={request['priority']}")
        delay = random.uniform(1, MAX_PROCESSING_PAUSE)
        time.sleep(delay)
        print(f"Done in {delay:.1f}s. Queue size: {request_queue.qsize()}")
    else:
        print("Queue is empty, nothing to process.")


def auto_mode():
    count = random.randint(1, COUNT_OF_REQUESTS)
    print(f"\nGenerating {count} requests")
    for _ in range(count):
        generate_request()
    print(f"\nProcessing {count} requests")
    while not request_queue.empty():
        process_request()

def main():
    print("=== Service Center Request System ===")
    print("Auto mode runs continuously. Press Enter to run next cycle, 'q' to quit.\n")

    while True:
        auto_mode()
        command = input("Press Enter for next cycle or 'q' to quit: ").strip().lower()
        if command == "q":
            print("Exiting. Goodbye!")
            break


if __name__ == "__main__":
    main()
